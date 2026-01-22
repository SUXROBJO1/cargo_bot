import os
import re
import sqlite3
import secrets
import csv
from datetime import datetime
from io import StringIO

from dotenv import load_dotenv

from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton,
    FSInputFile
)
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


# =========================
# CONFIG
# =========================
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# ADMIN_ID'ni saqlash
try:
    ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
except (ValueError, TypeError):
    ADMIN_ID = 0
    print("⚠️  ADMIN_ID noto'g'ri! Admin panel ishlamaydi.")

# GROUP_ID'ni saqlash (guruhga yuborish uchun)
try:
    GROUP_ID = int(os.getenv("GROUP_ID", "0"))
except (ValueError, TypeError):
    GROUP_ID = 0
    print("⚠️  GROUP_ID noto'g'ri! Guruhga yuborish ishlamaydi.")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN topilmadi. .env ichiga BOT_TOKEN=... yozing!")

DB_NAME = "cargo.db"
PRICE_PER_KG_YEN = 2000


# =========================
# DATABASE
# =========================
def init_db() -> None:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS shipments (
            id TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            direction TEXT NOT NULL,
            weight REAL NOT NULL,
            photo_file_id TEXT NOT NULL,
            description TEXT NOT NULL,
            sender_name TEXT,
            receiver_name TEXT,
            receiver_address TEXT,
            payment_status TEXT,
            notes TEXT,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_shipment(shipment_id: str, user_id: int, direction: str, weight: float,
                  photo_file_id: str, description: str, created_at: str,
                  sender_name: str = "", receiver_name: str = "", 
                  receiver_address: str = "", payment_status: str = "",
                  notes: str = "") -> None:
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO shipments (id, user_id, direction, weight, photo_file_id, description, 
                              sender_name, receiver_name, receiver_address, payment_status, notes, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (shipment_id, user_id, direction, weight, photo_file_id, description,
          sender_name, receiver_name, receiver_address, payment_status, notes, created_at))
    conn.commit()
    conn.close()


def get_shipment(shipment_id: str):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, user_id, direction, weight, photo_file_id, description, 
               sender_name, receiver_name, receiver_address, payment_status, notes, created_at
        FROM shipments
        WHERE id = ?
    """, (shipment_id,))
    row = cur.fetchone()
    conn.close()
    return row


def get_all_shipments():
    """Barcha yuklarni olish (admin uchun)"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, user_id, direction, weight, photo_file_id, description, 
               sender_name, receiver_name, receiver_address, payment_status, notes, created_at
        FROM shipments ORDER BY created_at DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


def get_user_shipments(user_id: int):
    """Foydalanuvchining yuklarini olish"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, user_id, direction, weight, photo_file_id, description, 
               sender_name, receiver_name, receiver_address, payment_status, notes, created_at
        FROM shipments WHERE user_id = ? ORDER BY created_at DESC
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


def delete_shipment(shipment_id: str) -> bool:
    """Yuklarni o'chirish"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM shipments WHERE id = ?", (shipment_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted


def update_shipment(shipment_id: str, **kwargs) -> bool:
    """Yuk ma'lumotlarini yangilash"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    
    allowed_fields = {'sender_name', 'receiver_name', 'receiver_address', 'payment_status', 'notes'}
    updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
    
    if not updates:
        conn.close()
        return False
    
    set_clause = ", ".join(f"{k} = ?" for k in updates.keys())
    values = list(updates.values()) + [shipment_id]
    
    cur.execute(f"UPDATE shipments SET {set_clause} WHERE id = ?", values)
    conn.commit()
    updated = cur.rowcount > 0
    conn.close()
    return updated


def get_statistics():
    """Statistika olish"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    
    cur.execute("SELECT COUNT(*) FROM shipments")
    total_count = cur.fetchone()[0]
    
    cur.execute("SELECT SUM(weight) FROM shipments")
    total_weight = cur.fetchone()[0] or 0
    
    cur.execute("SELECT SUM(weight * ?) FROM shipments", (PRICE_PER_KG_YEN,))
    total_revenue = cur.fetchone()[0] or 0
    
    cur.execute("SELECT COUNT(*) FROM shipments WHERE direction LIKE '%Yaponiyadan%'")
    japan_to_uz = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM shipments WHERE direction LIKE '%Yaponiyaga%'")
    uz_to_japan = cur.fetchone()[0]
    
    conn.close()
    return {
        'total_count': total_count,
        'total_weight': total_weight,
        'total_revenue': int(total_revenue),
        'japan_to_uz': japan_to_uz,
        'uz_to_japan': uz_to_japan
    }


def export_to_csv():
    """CSV ga eksport qilish"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, user_id, direction, weight, description, 
               sender_name, receiver_name, receiver_address, payment_status, notes, created_at
        FROM shipments ORDER BY created_at DESC
    """)
    rows = cur.fetchall()
    conn.close()
    
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', 'User ID', 'Direction', 'Weight (kg)', 'Description', 
                     'Sender', 'Receiver', 'Address', 'Payment Status', 'Notes', 'Created At'])
    writer.writerows(rows)
    
    return output.getvalue()


# =========================
# KEYBOARDS
# =========================
def kb_main() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📦 Yukni jo'natish")],
            [KeyboardButton(text="🔎 Yukni tekshirish")],
            [KeyboardButton(text="👤 Mening yuklarim")],
            [KeyboardButton(text="⚙️ Admin panel")],
        ],
        resize_keyboard=True
    )


def kb_direction() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🇯🇵 Yaponiyadan → 🇺🇿 Uzbekistonga")],
            [KeyboardButton(text="🇺🇿 Uzbekistondan → 🇯🇵 Yaponiyaga")],
            [KeyboardButton(text="⬅️ Orqaga")],
        ],
        resize_keyboard=True
    )


def kb_place() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="✅ Yukni joylashtirish")],
            [KeyboardButton(text="⬅️ Orqaga")],
        ],
        resize_keyboard=True
    )


def kb_back() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="⬅️ Orqaga")]],
        resize_keyboard=True
    )


def kb_payment_status() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="💴 Yaponiyadan to'landi")],
            [KeyboardButton(text="💵 Uzbekistondan to'landi")],
            [KeyboardButton(text="⬅️ Orqaga")],
        ],
        resize_keyboard=True
    )


def kb_admin() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📊 Statistika")],
            [KeyboardButton(text="📋 Barcha yuklarni ko'rish")],
            [KeyboardButton(text="📥 CSV ga eksport")],
            [KeyboardButton(text="⬅️ Orqaga")],
        ],
        resize_keyboard=True
    )


def kb_copy_id(shipment_id: str) -> InlineKeyboardMarkup:
    """
    Ikkita tugma: ID nusxalash va guruhga yuborish
    """
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📌 ID ni nusxalash",
                    switch_inline_query_current_chat=shipment_id
                ),
                InlineKeyboardButton(
                    text="📤 Guruhga yuborish",
                    callback_data=f"send_to_group:{shipment_id}"
                )
            ]
        ]
    )


# =========================
# STATES
# =========================
class NewShipment(StatesGroup):
    choosing_direction = State()
    waiting_place_confirm = State()
    waiting_weight = State()
    waiting_photo = State()
    waiting_description = State()
    waiting_sender_name = State()
    waiting_receiver_name = State()
    waiting_receiver_address = State()
    waiting_payment_status = State()
    waiting_notes = State()


class CheckShipment(StatesGroup):
    waiting_id = State()


class EditShipment(StatesGroup):
    choosing_id = State()
    choosing_field = State()
    editing_value = State()


# =========================
# HELPERS
# =========================
def generate_id() -> str:
    return secrets.token_hex(5).upper()  # 10 ta HEX


def parse_weight(text: str) -> float:
    t = (text or "").strip().replace(",", ".")
    if not re.fullmatch(r"\d+(\.\d+)?", t):
        raise ValueError("format")
    w = float(t)
    if w <= 0 or w > 1000:
        raise ValueError("range")
    return w


def calc_total_yen(weight: float) -> int:
    return int(round(weight * PRICE_PER_KG_YEN))


# =========================
# BOT / DISPATCHER
# =========================
dp = Dispatcher()


# =========================
# HANDLERS
# =========================
@dp.message(CommandStart())
async def start_cmd(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Assalomu alaykum! Cargo botga xush kelibsiz.\n\nTanlang:",
        reply_markup=kb_main()
    )


@dp.callback_query(F.data.startswith("send_to_group:"))
async def send_to_group(callback: CallbackQuery):
    """Yuklarni guruhga yuborish"""
    if GROUP_ID == 0:
        await callback.answer("❌ Guruh ID'si o'rnatilmagan!", show_alert=True)
        return
    
    shipment_id = callback.data.replace("send_to_group:", "")
    shipment = get_shipment(shipment_id)
    
    if not shipment:
        await callback.answer("❌ Yuk topilmadi!", show_alert=True)
        return
    
    (_id, user_id, direction, weight, photo_file_id, description,
     sender_name, receiver_name, receiver_address, payment_status, notes, created_at) = shipment
    total_yen = calc_total_yen(weight)
    
    caption = (
        "📦 <b>YUK MA'LUMOTI</b>\n\n"
        f"🆔 ID: <b>{_id}</b>\n"
        f"📍 Yo'nalish: {direction}\n"
        f"⚖️ Og'irlik: {weight} kg\n"
        f"💴 Narx: {weight} × {PRICE_PER_KG_YEN} = {total_yen} yen\n"
        f"📝 Tavsif: {description}\n"
        f"📤 Jo'natuvchi: {sender_name or '—'}\n"
        f"📥 Qabul qiluvchi: {receiver_name or '—'}\n"
        f"📮 Manzil: {receiver_address or '—'}\n"
        f"💳 Tulov: {payment_status or '—'}\n"
        f"📌 Izohlar: {notes or '—'}"
    )
    
    try:
        await callback.bot.send_photo(
            chat_id=GROUP_ID,
            photo=photo_file_id,
            caption=caption,
            parse_mode="HTML"
        )
        await callback.answer("✅ Guruhga yuborildi!", show_alert=True)
    except Exception as e:
        await callback.answer(f"❌ Xato: {str(e)}", show_alert=True)
        print(f"Error sending to group: {e}")


@dp.message(F.text == "⬅️ Orqaga")
async def back_to_main(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Bosh menyu:", reply_markup=kb_main())


# ---- 1) Yukni jo'natish ----
@dp.message(F.text == "📦 Yukni jo'natish")
async def send_start(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(NewShipment.choosing_direction)
    await message.answer("Yo'nalishni tanlang:", reply_markup=kb_direction())


@dp.message(NewShipment.choosing_direction, F.text.in_({
    "🇯🇵 Yaponiyadan → 🇺🇿 Uzbekistonga",
    "🇺🇿 Uzbekistondan → 🇯🇵 Yaponiyaga"
}))
async def direction_chosen(message: Message, state: FSMContext):
    await state.update_data(direction=message.text)
    await state.set_state(NewShipment.waiting_place_confirm)
    await message.answer("✅ Davom etish uchun bosing:", reply_markup=kb_place())


@dp.message(NewShipment.choosing_direction)
async def direction_invalid(message: Message, state: FSMContext):
    await message.answer("Iltimos, yo'nalishni tugma orqali tanlang.", reply_markup=kb_direction())


@dp.message(NewShipment.waiting_place_confirm, F.text == "✅ Yukni joylashtirish")
async def place_confirm(message: Message, state: FSMContext):
    await state.set_state(NewShipment.waiting_weight)
    await message.answer(
        f"Yuk og'irligini kiriting (kg).\n"
        f"Narx: 1 kg = {PRICE_PER_KG_YEN} yen\n"
        f"Masalan: 2.5",
        reply_markup=kb_back()
    )


@dp.message(NewShipment.waiting_place_confirm)
async def place_invalid(message: Message, state: FSMContext):
    await message.answer("✅ 'Yukni joylashtirish' tugmasini bosing.", reply_markup=kb_place())


@dp.message(NewShipment.waiting_weight)
async def weight_get(message: Message, state: FSMContext):
    try:
        w = parse_weight(message.text)
    except ValueError as e:
        if str(e) == "format":
            await message.answer("Og'irlik format xato. Masalan: 2.5 yoki 3")
        else:
            await message.answer("Og'irlik 0 dan katta va 1000 dan kichik bo'lishi kerak.")
        return

    total = calc_total_yen(w)
    await state.update_data(weight=w, total_yen=total)
    await state.set_state(NewShipment.waiting_photo)

    await message.answer(
        f"✅ Og'irlik: {w} kg\n"
        f"💴 Jami: {w} × {PRICE_PER_KG_YEN} = {total} yen\n\n"
        f"Endi yuk rasmini yuboring (FOTO):",
        reply_markup=kb_back()
    )


@dp.message(NewShipment.waiting_photo, F.photo)
async def photo_get(message: Message, state: FSMContext):
    photo_file_id = message.photo[-1].file_id
    await state.update_data(photo_file_id=photo_file_id)
    await state.set_state(NewShipment.waiting_description)
    await message.answer("Yuk nima ekanligini tavsiflab yozing:", reply_markup=kb_back())


@dp.message(NewShipment.waiting_photo)
async def photo_invalid(message: Message, state: FSMContext):
    await message.answer("Iltimos, rasmni FOTO ko'rinishida yuboring.")


@dp.message(NewShipment.waiting_description)
async def desc_get(message: Message, state: FSMContext):
    desc = (message.text or "").strip()
    if len(desc) < 3:
        await message.answer("Tavsif juda qisqa. Iltimos, batafsil yozing.")
        return

    await state.update_data(description=desc)
    await state.set_state(NewShipment.waiting_sender_name)
    await message.answer("Jo'natuvchining ismi va familiyasini kiriting:", reply_markup=kb_back())


@dp.message(NewShipment.waiting_sender_name)
async def sender_name_get(message: Message, state: FSMContext):
    sender_name = (message.text or "").strip()
    if len(sender_name) < 2:
        await message.answer("Ism juda qisqa. Iltimos, to'liq ism kiriting.")
        return
    
    await state.update_data(sender_name=sender_name)
    await state.set_state(NewShipment.waiting_receiver_name)
    await message.answer("Qabul qiluvchining ismi va familiyasini kiriting:", reply_markup=kb_back())


@dp.message(NewShipment.waiting_receiver_name)
async def receiver_name_get(message: Message, state: FSMContext):
    receiver_name = (message.text or "").strip()
    if len(receiver_name) < 2:
        await message.answer("Ism juda qisqa. Iltimos, to'liq ism kiriting.")
        return
    
    await state.update_data(receiver_name=receiver_name)
    await state.set_state(NewShipment.waiting_receiver_address)
    await message.answer("Qabul qiluvchining to'liq manzilini kiriting:", reply_markup=kb_back())


@dp.message(NewShipment.waiting_receiver_address)
async def receiver_address_get(message: Message, state: FSMContext):
    address = (message.text or "").strip()
    if len(address) < 5:
        await message.answer("Manzil juda qisqa. Iltimos, to'liq manzilni kiriting.")
        return
    
    await state.update_data(receiver_address=address)
    await state.set_state(NewShipment.waiting_payment_status)
    await message.answer("Tulov qaysi tomondan qilindi?", reply_markup=kb_payment_status())


@dp.message(NewShipment.waiting_payment_status, F.text.in_({
    "💴 Yaponiyadan to'landi",
    "💵 Uzbekistondan to'landi"
}))
async def payment_status_get(message: Message, state: FSMContext):
    await state.update_data(payment_status=message.text)
    await state.set_state(NewShipment.waiting_notes)
    await message.answer("Qo'shimcha eslatmalar yoki izohlar (ixtiyoriy - bo'sh qoldirsa bo'ladi):", reply_markup=kb_back())


@dp.message(NewShipment.waiting_payment_status)
async def payment_status_invalid(message: Message, state: FSMContext):
    await message.answer("Iltimos, tugma orqali tanlang.", reply_markup=kb_payment_status())


@dp.message(NewShipment.waiting_notes)
async def notes_get(message: Message, state: FSMContext):
    try:
        notes = (message.text or "").strip()
        
        data = await state.get_data()
        direction = data["direction"]
        weight = data["weight"]
        total_yen = data["total_yen"]
        photo_file_id = data["photo_file_id"]
        description = data["description"]
        sender_name = data["sender_name"]
        receiver_name = data["receiver_name"]
        receiver_address = data["receiver_address"]
        payment_status = data["payment_status"]

        shipment_id = generate_id()
        while get_shipment(shipment_id) is not None:
            shipment_id = generate_id()

        created_at = datetime.utcnow().isoformat(timespec="seconds")

        save_shipment(
            shipment_id=shipment_id,
            user_id=message.from_user.id,
            direction=direction,
            weight=weight,
            photo_file_id=photo_file_id,
            description=description,
            sender_name=sender_name,
            receiver_name=receiver_name,
            receiver_address=receiver_address,
            payment_status=payment_status,
            notes=notes,
            created_at=created_at
        )

        await state.clear()

        no_notes = "Yo'q"
        await message.answer(
            "✅ Yuk saqlandi!\n\n"
            f"🆔 Mahsulot ID: <b>{shipment_id}</b>\n"
            f"⚖️ Og'irlik: {weight} kg\n"
            f"💴 Jami: {total_yen} yen\n"
            f"📤 Jo'natuvchi: {sender_name}\n"
            f"📥 Qabul qiluvchi: {receiver_name}\n"
            f"📍 Manzil: {receiver_address}\n"
            f"💳 Tulov: {payment_status}\n"
            f"📝 Izohlar: {notes or no_notes}\n\n"
            "ID ni yo'qotmang.",
            parse_mode="HTML",
            reply_markup=kb_main()
        )

        await message.answer("📌 ID ni nusxalash:", reply_markup=kb_copy_id(shipment_id))
    except Exception as e:
        await message.answer(f"❌ Xato bo'ldi: {str(e)}\n\n⬅️ Orqaga tugmasini bosing.")
        print(f"Error in notes_get: {e}")
        import traceback
        traceback.print_exc()


# ---- 3) Mening yuklarim ----
@dp.message(F.text == "👤 Mening yuklarim")
async def my_shipments(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    shipments = get_user_shipments(user_id)
    
    if not shipments:
        await message.answer(
            "Sizning hali yuklaringiz yo'q.",
            reply_markup=kb_main()
        )
        return
    
    text = f"📦 Sizning <b>{len(shipments)}</b> ta yukaringiz:\n\n"
    for row in shipments[:10]:  # Birinchi 10 ta
        _id, user_id, direction, weight, _, description, sender_name, receiver_name, _, payment_status, _, created_at = row
        total_yen = calc_total_yen(weight)
        text += (
            f"🆔 {_id}\n"
            f"📤 {sender_name} → 📥 {receiver_name}\n"
            f"⚖️ {weight} kg | 💴 {total_yen} yen\n"
            f"💳 {payment_status}\n"
            f"📝 {description[:30]}...\n\n"
        )
    
    await message.answer(text, parse_mode="HTML", reply_markup=kb_main())


# ---- 4) Admin panel ----
@dp.message(F.text == "⚙️ Admin panel")
async def admin_panel(message: Message, state: FSMContext):
    await state.clear()
    
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Siz admin emassiz!", reply_markup=kb_main())
        return
    
    await message.answer("🔧 Admin panelga xush kelibsiz!", reply_markup=kb_admin())


@dp.message(F.text == "📊 Statistika")
async def show_statistics(message: Message, state: FSMContext):
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Ruxsat yo'q!", reply_markup=kb_main())
        return
    
    stats = get_statistics()
    
    text = (
        f"📊 <b>BOT STATISTIKASI</b>\n\n"
        f"📦 Jami yuklar: <b>{stats['total_count']}</b>\n"
        f"⚖️ Jami og'irlik: <b>{stats['total_weight']:.2f}</b> kg\n"
        f"💰 Jami daromad: <b>{stats['total_revenue']}</b> yen\n\n"
        f"🇯🇵 Yaponiyadan → Uzbekistonga: {stats['japan_to_uz']}\n"
        f"🇺🇿 Uzbekistondan → Yaponiyaga: {stats['uz_to_japan']}"
    )
    
    await message.answer(text, parse_mode="HTML", reply_markup=kb_admin())


@dp.message(F.text == "📋 Barcha yuklarni ko'rish")
async def show_all_shipments(message: Message, state: FSMContext):
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Ruxsat yo'q!", reply_markup=kb_main())
        return
    
    shipments = get_all_shipments()
    
    if not shipments:
        await message.answer("Hali yuklarni yo'q.", reply_markup=kb_admin())
        return
    
    text = f"📋 Barcha yuklarni (<b>{len(shipments)}</b> ta):\n\n"
    for row in shipments[:20]:  # Birinchi 20 ta
        _id, user_id, direction, weight, _, description, sender_name, receiver_name, address, payment_status, notes, created_at = row
        total_yen = calc_total_yen(weight)
        text += (
            f"🆔 {_id}\n"
            f"👤 {sender_name} → {receiver_name}\n"
            f"⚖️ {weight} kg | 💴 {total_yen} yen\n"
            f"💳 {payment_status}\n"
            f"📍 {address[:30]}\n\n"
        )
    
    await message.answer(text, parse_mode="HTML", reply_markup=kb_admin())


@dp.message(F.text == "📥 CSV ga eksport")
async def export_csv(message: Message, state: FSMContext):
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Ruxsat yo'q!", reply_markup=kb_main())
        return
    
    csv_content = export_to_csv()
    
    # CSV ni fayl sifatida yuborish
    from pathlib import Path
    csv_file = Path("shipments_export.csv")
    csv_file.write_text(csv_content)
    
    await message.answer_document(
        FSInputFile("shipments_export.csv"),
        caption="📥 Barcha yuklarning CSV eksporti",
        reply_markup=kb_admin()
    )


# ---- 5) Yuklarni o'chirish va tahrirlash ----
def format_shipment_info(row) -> str:
    """Yuk ma'lumotlarini formatlash"""
    _id, user_id, direction, weight, _, description, sender_name, receiver_name, address, payment_status, notes, created_at = row
    total_yen = calc_total_yen(weight)
    
    return (
        f"🆔 ID: <b>{_id}</b>\n"
        f"📍 Yo'nalish: {direction}\n"
        f"⚖️ Og'irlik: {weight} kg\n"
        f"💴 Jami: {total_yen} yen\n"
        f"📝 Tavsif: {description}\n"
        f"📤 Jo'natuvchi: {sender_name or '—'}\n"
        f"📥 Qabul qiluvchi: {receiver_name or '—'}\n"
        f"📮 Manzil: {address or '—'}\n"
        f"💳 Tulov: {payment_status or '—'}\n"
        f"📌 Izohlar: {notes or '—'}\n"
        f"🕒 Sana: {created_at} (UTC)"
    )


# ---- 6) Qidiruv va filtr ----
@dp.message(F.text == "🔎 Yukni tekshirish")
async def check_start(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(CheckShipment.waiting_id)
    await message.answer("Mahsulot ID raqamini kiriting (10 ta belgi):", reply_markup=kb_back())


@dp.message(CheckShipment.waiting_id)
async def check_by_id(message: Message, state: FSMContext):
    shipment_id = (message.text or "").strip().upper()

    if not re.fullmatch(r"[0-9A-F]{10}", shipment_id):
        await message.answer("ID noto'g'ri. Masalan: A3F9C1D2E0 (10 ta belgi).")
        return

    row = get_shipment(shipment_id)
    if not row:
        await message.answer("❌ Bunday ID topilmadi. Qayta tekshirib yuboring.")
        return

    await state.clear()

    (_id, user_id, direction, weight, photo_file_id, description, 
     sender_name, receiver_name, receiver_address, payment_status, notes, created_at) = row
    total_yen = calc_total_yen(weight)

    caption = (
        "✅ Yuk ma'lumotlari:\n\n"
        f"🆔 ID: <b>{_id}</b>\n"
        f"📍 Yo'nalish: {direction}\n"
        f"⚖️ Og'irlik: {weight} kg\n"
        f"💴 Narx: {weight} × {PRICE_PER_KG_YEN} = {total_yen} yen\n"
        f"📝 Tavsif: {description}\n"
        f"📤 Jo'natuvchi: {sender_name or '—'}\n"
        f"📥 Qabul qiluvchi: {receiver_name or '—'}\n"
        f"📮 Manzil: {receiver_address or '—'}\n"
        f"💳 Tulov: {payment_status or '—'}\n"
        f"📌 Izohlar: {notes or '—'}\n"
        f"🕒 Sana: {created_at} (UTC)"
    )

    await message.answer_photo(
        photo=photo_file_id,
        caption=caption,
        parse_mode="HTML",
        reply_markup=kb_main()
    )
    await message.answer("📌 ID ni nusxalash:", reply_markup=kb_copy_id(_id))


# =========================
# RUN (NO BUGS: bot created inside async)
# =========================
async def main():
    init_db()

    bot = Bot(BOT_TOKEN)
    
    # Webhook'ni o'chirish (agar o'rnatilgan bo'lsa)
    try:
        await bot.delete_webhook(drop_pending_updates=True)
    except Exception as e:
        print(f"[INFO] Webhook cleanup: {str(e)[:50]}")
    
    print("[OK] Bot ishga tushdi...")
    print(f"[INFO] Admin ID: {ADMIN_ID if ADMIN_ID else 'Ornatilmagan'}")
    print("[INFO] Polling boshlanmoqda... (24/7 active)")

    # Render.com uchun optimized polling settings
    await dp.start_polling(
        bot,
        allowed_updates=dp.resolve_used_update_types(),
        relax_timeout=10,  # Timeout qisqartirish
        timeout=30,        # Max wait time
        interval=1         # Polling interval (soniyalarda)
    )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
