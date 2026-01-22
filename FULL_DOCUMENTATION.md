# 🤖 CARGO BOT - LENGKAP DOKUMENTASI (Yangilangan)

## 📋 XULOSA

8 ta yangi funksiya qo'shildi! Endi bot juda kuchliroq va funktsional!

---

## 🎯 YANGI XUSUSIYATLAR

### 1. **👤 Foydalanuvchi Profili**
- **Tugma**: `👤 Mening yuklarim`
- **Nima qiladi**: Sizning barcha yuklaringizni ko'rsatadi
- **Ma'lumotlar**: ID, yo'nalish, og'irlik, jo'natuvchi, qabul qiluvchi, tulov holati
- **Limit**: Birinchi 10 ta yuk ko'rsatiladi

### 2. **⚙️ Admin Panel**
- **Tugma**: `⚙️ Admin panel`
- **Ruxsat**: Faqat ADMIN_ID'da o'rnatilgan foydalanuvchi
- **Imkoniyatlar**:
  - 📊 Statistika
  - 📋 Barcha yuklarni ko'rish
  - 📥 CSV ga eksport

### 3. **📊 Statistika (Admin)**
Ko'rsatiladi:
- Jami yuklar soni
- Jami og'irlik (kg)
- Jami daromad (yen)
- Yaponiyadan → Uzbekistonga (soni)
- Uzbekistondan → Yaponiyaga (soni)

### 4. **📋 Barcha Yuklarni Ko'rish (Admin)**
- Barcha saqlangan yuklarni ko'rish
- Ega ID, jo'natuvchi, qabul qiluvchi, tulov holati
- Limit: 20 ta ko'rsatiladi

### 5. **📥 CSV Ga Eksport (Admin)**
- Barcha yuklarni CSV formatida chiqarish
- Fayl: `shipments_export.csv`
- Ustunlar: ID, User, Direction, Weight, Description, Sender, Receiver, Address, Payment Status, Notes, Date
- Excel/Google Sheets'da ochish mumkin

### 6. **📤 Jo'natuvchi Ismi**
- Yuk yuborishda: Jo'natuvchining ismi va familiyasini kiriting
- Tekshirishda: Kim jo'natganini ko'ring

### 7. **💳 Tulov Holati**
- Yo'nalish:
  - 💴 Yaponiyadan to'landi
  - 💵 Uzbekistondan to'landi
- Hamma ma'lumotlarga qosiladi

### 8. **📥 Qabul Qiluvchi + Manzil**
- Qabul qiluvchining ismi
- To'liq manzil (shahar, ko'cha, uy raqami va h.k.)
- Ma'lumotlar tekshirishda ko'rinadi

---

## 🔧 SETUP

### 1. `.env` Faylini Sozlang

```
BOT_TOKEN="your_token_here"
ADMIN_ID=YOUR_TELEGRAM_ID_HERE
```

**ADMIN_ID ni Olish**:
1. Telegram'da @userinfobot'ga yozing
2. Rasm ko'rsatiladi - ID'ni nusxalang
3. `.env`'da ADMIN_ID=... deb kiriting

### 2. Database Yangilangan
Eski `cargo.db`ni o'chirib tashlang:
```bash
del cargo.db
```
Bot birinchi ishga tushishda yangi struktura bilan qayta yaratiladi.

### 3. Botni Ishga Tushiring
```bash
python bot.py
```

---

## 📊 DATABASE STRUKTURI

```sql
CREATE TABLE shipments (
    id TEXT PRIMARY KEY,              -- Yuk ID (10 hex belgi)
    user_id INTEGER NOT NULL,         -- Telegram User ID
    direction TEXT NOT NULL,          -- "Yaponiyadan → Uzbekistonga" yoki "Uzbekistondan → Yaponiyaga"
    weight REAL NOT NULL,             -- Og'irlik (kg)
    photo_file_id TEXT NOT NULL,      -- Telegram photo ID
    description TEXT NOT NULL,        -- Yuk tavsifi ("kitob", "kiyim", h.k.)
    sender_name TEXT,                 -- Jo'natuvchi (NEW)
    receiver_name TEXT,               -- Qabul qiluvchi (NEW)
    receiver_address TEXT,            -- Manzil: "Toshkent, Beruniy 5, 12-uy" (NEW)
    payment_status TEXT,              -- "Yaponiyadan to'landi" yoki "Uzbekistondan to'landi" (NEW)
    notes TEXT,                       -- Qo'shimcha izohlar (NEW)
    created_at TEXT NOT NULL          -- UTC sana: "2025-01-22T15:30:45"
)
```

---

## 🎮 TUGMALAR

### Asosiy Menyu
```
📦 Yukni jo'natish
🔎 Yukni tekshirish
👤 Mening yuklarim         [YANGI]
⚙️ Admin panel             [YANGI]
```

### Admin Menyu (Parol bilan)
```
📊 Statistika              [YANGI]
📋 Barcha yuklarni ko'rish [YANGI]
📥 CSV ga eksport          [YANGI]
⬅️ Orqaga
```

### Yuk Yuborish Jarayoni
```
1. Yo'nalishni tanlang (Yaponiya → Uzbekiston / Uzbekiston → Yaponiya)
2. Joylashtirish tugmasini bosing
3. Og'irlikni kiriting (kg)
4. Rasmni yuboring (FOTO)
5. Tavsif yozing (kitob, kiyim, etc.)
6. Jo'natuvchining ismi      [YANGI]
7. Qabul qiluvchining ismi   [YANGI]
8. Manzilni kiriting         [YANGI]
9. Tulov holati tanlang      [YANGI]
10. Izohlar qo'shing (ixtiyoriy) [YANGI]
```

---

## 💰 NARX HISOBLASH

```
1 kg = 2000 yen
```

Misol:
- 2.5 kg × 2000 = 5000 yen
- 0.5 kg × 2000 = 1000 yen

---

## 📝 YANGI HANDLER'LAR

| Tugma | Funksiya | Ruxsat |
|-------|----------|--------|
| 👤 Mening yuklarim | `my_shipments()` | Hamma |
| ⚙️ Admin panel | `admin_panel()` | Admin |
| 📊 Statistika | `show_statistics()` | Admin |
| 📋 Barcha yuklarni ko'rish | `show_all_shipments()` | Admin |
| 📥 CSV ga eksport | `export_csv()` | Admin |

---

## 🔑 YANGI FUNKSIYALAR

```python
get_all_shipments()          # Barcha yuklarni olish
get_user_shipments(user_id)  # Foydalanuvchi yuklarini olish
delete_shipment(id)          # Yuklarni o'chirish
update_shipment(id, **kw)    # Yuk ma'lumotlarini yangilash
get_statistics()             # Statistika hisoblash
export_to_csv()              # CSV yaratish
```

---

## 🚨 XATOLARNI YECHISH

### "Ruxsat yo'q!" - Admin Panel'da
```
→ ADMIN_ID ni .env'da o'rnating
→ .env ni saqlang va botni qayta ishga tushiring
```

### "CSV fayli bo'lmadi"
```
→ Eski CSV faylini o'chirib tashlang: del shipments_export.csv
→ Qayta urinib ko'ring
```

### Database xatalari
```
→ Eski cargo.db ni o'chirib tashlang
→ Bot birinchi ishga tushishda yangi struktura bilan yaratiladi
```

---

## 📂 FAYLLAR

```
cargo_bot/
├── bot.py                    # Asosiy bot (748 qator!)
├── .env                      # Token va Admin ID
├── .env.example              # Namuna
├── requirements.txt          # Kutublar
├── cargo.db                  # SQLite database
├── README_NEW_FEATURES.md    # Xususiyatlar ro'yxati
├── QUICK_SETUP.md           # Tez setup
├── check_bot.py             # Tekshirish script
├── shipments_export.csv     # CSV eksport (yaratiladi)
└── logs/                    # Log fayllar
```

---

## ✅ CHEK-LIST

Botni ishga tushirishdan oldin:
- [ ] `.env`'da BOT_TOKEN mavjud
- [ ] `.env`'da ADMIN_ID mavjud
- [ ] `requirements.txt` o'rnatilgan (`pip install -r requirements.txt`)
- [ ] Python 3.8+ o'rnatilgan
- [ ] Telegram bot tokeni yaroqli

---

## 🎓 MISOLLAR

### Statistika Chiqarish
```python
stats = get_statistics()
print(stats['total_count'])      # Jami yuklar soni
print(stats['total_revenue'])    # Jami daromad
```

### Foydalanuvchi Yuklarini Ko'rish
```python
shipments = get_user_shipments(user_id=123456)
for shipment in shipments:
    print(shipment[0])  # ID
```

### CSV Eksport
```python
csv_content = export_to_csv()
# CSV formatidagi to'liq ma'lumot
```

---

## 🌟 KEYINGI O'ZGARISHLAR

Mumkin bo'lgan yangi xususiyatlar:
- ✏️ Yuklarni tahrirlash
- 🗑️ Yuklarni o'chirish (admin uchun)
- 📅 Filtr (sana bo'yicha)
- 📍 Xarita integratsiyasi
- 🔔 Xabarlar yuborish
- 💬 Foydalanuvchi chat

---

## 📞 YORDAM

Muammolar?
1. `check_bot.py` ishga tushiring: `python check_bot.py`
2. README_NEW_FEATURES.md o'qing
3. Log fayllarni tekshiring: `logs/` papkasi

---

## ✨ YAKUNIY

Bot hozir:
- ✅ 8 ta yangi funksiya
- ✅ Admin panel bilan
- ✅ CSV eksport
- ✅ Statistika
- ✅ Foydalanuvchi profili
- ✅ To'liq ma'lumot saqlash

**Botni ishga tushiring va endi yangi imkoniyatlardan foydalaning!** 🚀

---

*Yangilandi: 2025-01-22*
*Version: 2.0*
