# 🚀 YANGILANGAN XUSUSIYATLAR - QISQA QOLANMA

## ✨ 8 TA YANGI FUNKSIYASI QO'SHILDI:

### 1️⃣ **👤 FOYDALANUVCHI PROFILI**
- Tugma: `👤 Mening yuklarim`
- Sizning barcha yuklaringizni ko'rish
- Har bir yuk uchun: ID, shunaqa, og'irlik, jo'natuvchi, qabul qiluvchi

### 2️⃣ **⚙️ ADMIN PANEL**
- Tugma: `⚙️ Admin panel` (faqat admin uchun)
- Admin ID'sini .env'da o'rnating
- Admin tegishli funksiyalarga kirish

### 3️⃣ **📊 STATISTIKA (Admin)**
- Jami yuklar soni
- Jami og'irlik (kg)
- Jami daromad (yen)
- Yo'nalish bo'yicha tavsif

### 4️⃣ **📋 BARCHA YUKLARNI KO'RISH (Admin)**
- Database-dagi barcha ma'lumotlar
- Oyoq tasvir: birinchi 20 ta

### 5️⃣ **📥 CSV EKSPORT (Admin)**
- Yuklarni CSV formatida chiqarish
- Excel/Google Sheets'ga tushirish
- Fayl: `shipments_export.csv`

### 6️⃣ **JO'NATUVCHI VA QABUL QILUVCHI**
- Yugga jo'natuvchining ismi qo'shilish
- Qabul qiluvchining ismi va manzili
- Hamma ma'lumotlar ID'ga qosilgan

### 7️⃣ **TULOV HOLATI**
- Yo'nalish: "💴 Yaponiyadan to'landi" yoki "💵 Uzbekistondan to'landi"
- Ko'rish: ID orqali qidirganda ko'rinadi

### 8️⃣ **QISQA MA'LUMOTLAR**
- Jo'natuvchi kimligini
- Qabul qiluvchi manzili
- Tulov kimdan o'tganini
- Qo'shimcha izohlar

---

## ⚙️ SETUP (O'RNATISH)

### .env Faylini Yangilang:
```
BOT_TOKEN=YOUR_TOKEN
ADMIN_ID=YOUR_TELEGRAM_ID
```

Telegram ID'ingizni olish:
1. @userinfobot'ga yozing
2. ID'ni nusxalang
3. .env'da o'rnating

### Database Yangilash:
- Eski `cargo.db'ni o'chirib tashlang yoki yangi ustunlar avtomatik qo'shiladi

---

## 🎮 TUGMALAR

```
ASOSIY MENYU:
📦 Yukni jo'natish
🔎 Yukni tekshirish  
👤 Mening yuklarim [YANGI]
⚙️ Admin panel [YANGI]

ADMIN MENYU:
📊 Statistika [YANGI]
📋 Barcha yuklarni ko'rish [YANGI]
📥 CSV ga eksport [YANGI]
⬅️ Orqaga
```

---

## 📊 YUK SAQLASHDA HOZIR:

```
✅ ID (10 belgi)
✅ Og'irlik
✅ Tavsif
✅ Rasm
✅ Jo'natuvchining ismi [YANGI]
✅ Qabul qiluvchining ismi [YANGI]
✅ Qabul qiluvchi manzili [YANGI]
✅ Tulov holati (Yaponiya/Uzbekiston) [YANGI]
✅ Qo'shimcha izohlar [YANGI]
✅ Sana va vaqt
```

---

## 📁 DATABASE

New Columns:
- `sender_name` - Jo'natuvchi
- `receiver_name` - Qabul qiluvchi
- `receiver_address` - Manzil
- `payment_status` - Tulov holati
- `notes` - Izohlar

---

## 🔒 ADMIN RUXSAT

Admin tekshiruvini boshlang:
```python
if message.from_user.id != ADMIN_ID:
    await message.answer("❌ Ruxsat yo'q!")
```

Admin ID .env'da o'rnatilmasa, admin panel bo'lmaydi.

---

## 📝 ESLATMALAR

- CSV fayli ishchi papkada saqlanadi
- Barcha vaqtlar UTC'da
- Rasmlar Telegram'da saqlanadi
- Database SQLite'da lokal saqlanadi

---

## ✅ TAYYOR!

Botni ishga tushiring:
```bash
python bot.py
```

Barchasi tayyor! 🎉
