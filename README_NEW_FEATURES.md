# 🤖 Cargo Bot - Yangilangan Funksiyalar

## Yangi Xususiyatlar

### 1️⃣ Admin Panel (⚙️ Admin panel)
- **Statistika ko'rish** - Jami yukar, og'irlik va daromad
- **Barcha yuklarni ko'rish** - Database-dagi barcha ma'lumotlar
- **CSV ga eksport** - Yuklarni Excel/Google Sheets'ga chiqarish

### 2️⃣ Foydalanuvchi Profili (👤 Mening yuklarim)
- Sizning barcha yuklaringizni ko'rish
- Har bir yuk uchun to'liq ma'lumot
- ID, jo'natuvchi, qabul qiluvchi, tulov holati

### 3️⃣ Yuk Yuborish Jarayoni (📦 Yukni jo'natish)
Endi yangilangan malumot:
- **Jo'natuvchining ismi** - Kim jo'natmoqda
- **Qabul qiluvchining ismi** - Kim qabul qilmoqda
- **Qabul qiluvchining manzili** - To'liq address
- **Tulov holati** - Yaponiyadan yoki Uzbekistondan to'landi
- **Izohlar/Eslatmalar** - Qo'shimcha ma'lumot

### 4️⃣ Yuk Tekshirish (🔎 Yukni tekshirish)
- ID orqali yuk qidirish
- Barcha ma'lumotlar: jo'natuvchi, qabul qiluvchi, manzil, tulov holati
- Rasmni ko'rish va ekstrakt ma'lumotlar

### 5️⃣ Statistika (📊 Statistika) - Admin uchun
```
📦 Jami yuklar: X ta
⚖️ Jami og'irlik: Y kg
💰 Jami daromad: Z yen
🇯🇵 Yaponiyadan → Uzbekistonga: A ta
🇺🇿 Uzbekistondan → Yaponiyaga: B ta
```

### 6️⃣ CSV Eksport (📥 CSV ga eksport) - Admin uchun
- Barcha yuklarni CSV formatida chiqarish
- Excel'da ochish uchun tayyor
- Ustunlar: ID, User, Direction, Weight, Description, Sender, Receiver, Address, Payment Status, Notes

## Setup (O'rnatish)

### 1. .env Faylini Sozlash
```
BOT_TOKEN=YOUR_BOT_TOKEN_HERE
ADMIN_ID=YOUR_TELEGRAM_ID_HERE
```

ADMIN_ID ni olish:
1. @BotFather'ga yozing
2. /getid ni yuborish (yoki @userinfobot dan foydalanish)
3. Sizning Telegram ID'ingizni nusxalang

### 2. Database
- `cargo.db` avtomatik yaratiladi
- Yangi ustunlar: sender_name, receiver_name, receiver_address, payment_status, notes

### 3. Botni Ishga Tushurish
```bash
python bot.py
```

## Tugmalar va Komandalar

### Asosiy Menyu
- 📦 Yukni jo'natish - Yangi yuk qo'shish
- 🔎 Yukni tekshirish - ID orqali qidirish
- 👤 Mening yuklarim - Foydalanuvchining yuklari
- ⚙️ Admin panel - Admin funksiyalari

### Admin Menyu
- 📊 Statistika - Umumiy statistika
- 📋 Barcha yuklarni ko'rish - Hamma yukarni listini
- 📥 CSV ga eksport - Excel formatida chiqarish
- ⬅️ Orqaga - Asosiy menyu

## Database Tuzilmasi

```sql
CREATE TABLE shipments (
    id TEXT PRIMARY KEY,              -- Yuk ID (10 ta belgi)
    user_id INTEGER NOT NULL,         -- Telegram User ID
    direction TEXT NOT NULL,          -- Yo'nalish (Yaponiya/Uzbekiston)
    weight REAL NOT NULL,             -- Og'irlik (kg)
    photo_file_id TEXT NOT NULL,      -- Rasmning Telegram ID
    description TEXT NOT NULL,        -- Yuk tavsifi
    sender_name TEXT,                 -- Jo'natuvchining ismi
    receiver_name TEXT,               -- Qabul qiluvchining ismi
    receiver_address TEXT,            -- To'liq manzil
    payment_status TEXT,              -- Tulov holati
    notes TEXT,                       -- Izohlar
    created_at TEXT NOT NULL          -- Sana va vaqt
)
```

## Funksiyalar Ro'yxati

- `init_db()` - Database o'rnatish
- `save_shipment()` - Yuk qo'shish
- `get_shipment()` - ID orqali yuk olish
- `get_all_shipments()` - Barcha yuklarni olish
- `get_user_shipments()` - Foydalanuvchi yuklarini olish
- `delete_shipment()` - Yuklarni o'chirish
- `update_shipment()` - Yuk ma'lumotlarini yangilash
- `get_statistics()` - Statistika hisoblash
- `export_to_csv()` - CSV ga eksport

## Eslatmalar

✅ Admin ID .env'da o'rnatilmagan bo'lsa, admin panel qayt bo'ladi
✅ CSV fayllar `shipments_export.csv` sifatida saqlanadi
✅ Rasmlar Telegram serverlarida saqlanadi
✅ Database lokal SQLite'da
✅ Barcha vaqtlar UTC'da

## Muammolar va Yechimlar

❌ "ADMIN_ID topilmadi" - .env'da ADMIN_ID ni qo'shing
❌ "Ruxsat yo'q" - Admin panel faqat admin uchun
❌ CSV yaratilmadi - requirements.txt'da csv package bor, lekin Python'da built-in

## Keyingi O'zgarishlar Uchun

- Tulov usulini yangilash
- Yuk statusini (In Transit, Delivered) qo'shish
- Xabar yuborish (broadcast)
- Filtr qilish (sana, holat bo'yicha)
