# 🚀 Cargo Bot - Render.com Deploy Guide

## 24/7 ACTIVE BOT SETUP

Bot har doim ishlaydi - har qanday joydan Telegram'da ishlatsa bo'ladi!

---

## ⚡ TEZKOR SETUP (5 MINUT)

### Step 1: GitHub'da Repository
```bash
git init
git add .
git commit -m "Cargo bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/cargo_bot.git
git push -u origin main
```

### Step 2: Render.com'da Deploy
1. https://render.com ga o'ting
2. GitHub bilan login qiling
3. **"New"** → **"Web Service"**
4. `cargo_bot` repository'ni tanlang
5. **Build Command**: `pip install -r requirements.txt`
6. **Start Command**: `python bot.py`

### Step 3: Environment Variables (MUHIM!)
```
BOT_TOKEN = 8549372439:AAF7iKcu5nBQkKbmOgUy3unOhTrO-taiio4
ADMIN_ID = 7047247308
GROUP_ID = -1003630416366
```

### Step 4: Deploy!
**"Deploy"** bosing va 2 daqiqa kutingmi... ✅

---

## ✅ Bot Ishga Tushishini Tekshirish

Telegram'da `/start` yuboring:
```
✅ Javob bersa = Deployed! 🎉
❌ No reply = Check Render logs
```

---

## 📊 Monitoring

**Render Dashboard** → **cargo-bot** → **Logs**

Real-time log ko'rishing mumkin!

---

## 💰 Narx

- **Free Plan**: $0/month (⚠️ Har 15 min inakytiv bo'lsa o'chadi)
- **Starter Plan**: $7/month ✅ **(24/7 GUARANTEED)**

**Tavsiya**: Starter Plan ($7/month) = Hamma vaqt active!

---

## 📁 Qanday Fayllar Kerak

```
cargo_bot/
├── bot.py              ← Main bot code
├── requirements.txt    ← Dependencies
├── Procfile           ← Render config
├── runtime.txt        ← Python version
├── render.yaml        ← Deploy config
├── .env               ← Secrets (DON'T PUSH!)
├── .env.example       ← Template (push qiling)
├── .gitignore         ← Ignore rules
└── cargo.db           ← Database
```

---

## 🔐 .env Masalasi

⚠️ **HECH QACHON .env'ni GitHub'ga push qilmang!**

**Render'da Secrets:**
1. **Settings** → **Environment Variables**
2. `BOT_TOKEN`, `ADMIN_ID`, `GROUP_ID` qo'shingmi
3. Save ✅

---

## 🆘 Muammolar

### Bot javob bermilyapti?
```
1. Render Logs ko'ring
2. BOT_TOKEN to'g'ri ekanini tekshiring
3. Service "Live" yoki "Updating"?
4. /start test qilib ko'ring
```

### "Cannot find module aiogram"?
```
requirements.txt to'g'ri ekanini tekshiring
```

### Database not found?
```
Render'da new database yarating
cargo.db yaratiladi avtomatik
```

---

## 🎯 OXIRGI QADAM

```bash
git push origin main
```

Render avtomatik redeploy qiladi! 🚀

---

## 📞 Kontakt

Muammo bo'lsa, Render Support: https://support.render.com

**TAYYOR! BOT 24/7 ISHLAMOQDA!** ✅
