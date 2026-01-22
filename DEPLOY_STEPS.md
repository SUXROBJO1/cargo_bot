# 🚀 RENDER.COM'DA 24/7 BOT DEPLOY - QADAMLAR

## ⚠️ OLINGAN FAYLLAR

Tayyorlanmamiz:
```
✅ Procfile          - Render uchun start command
✅ runtime.txt       - Python version (3.11.7)
✅ render.yaml       - Deployment config
✅ .gitignore        - GitHub secrets protect
✅ .env.example      - Template (real values yo'q)
✅ RENDER_DEPLOY.md  - Lengkap guide
✅ GITHUB_SETUP.md   - GitHub + Render bridge
```

---

## 🎯 QADAMLAR (BOSHLANG)

### 1️⃣ GitHub Account (Agar yo'q bo'lsa)
- https://github.com ga o'ting
- Sign up (email + password)
- Email verify qilingmi

### 2️⃣ Git Setup (Windows)
```powershell
# Terminal/PowerShell'da:
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

### 3️⃣ Cargo Bot Repository'ni GitHub'da Yarating
- GitHub.com → **"New"** (green button)
- **Repository name**: `cargo_bot`
- **Public** (tanlang)
- **"Create repository"**

### 4️⃣ Local Project'ni GitHub'ga Push Qiling
```powershell
# Cargo bot directory'da:
cd C:\Users\User\Desktop\cargo_bot

# Git init
git init
git add .
git commit -m "Initial commit - Cargo Bot"

# Branch rename
git branch -M main

# Remote add (GITHUB_URL o'zingizniki bilan almashtiring!)
git remote add origin https://github.com/YOUR_USERNAME/cargo_bot.git

# Push
git push -u origin main
```

**Git push'da error bo'lsa:**
```powershell
git config --global credential.helper store
```

---

## 🌐 RENDER.COM'DA DEPLOY

### 1️⃣ Render Account Yaratish
- https://render.com ga o'ting
- **"Sign up"** → GitHub bilan login
- Email verify qilingmi

### 2️⃣ Service Yaratish
1. Render Dashboard → **"New +"** (top right)
2. **"Web Service"** (yoki "Background Worker")
3. **"Connect a repository"**
4. GitHub authorize qilingmi
5. `cargo_bot` tanlang → **"Connect"**

### 3️⃣ Service Sozlash
| Setting | Value |
|---------|-------|
| **Name** | cargo-bot |
| **Environment** | Python 3 |
| **Region** | Frankfurt (yoki closest) |
| **Branch** | main |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python bot.py` |
| **Plan** | Free (yoki Starter $7) |

### 4️⃣ Environment Variables (MUHIM!)
1. Render Dashboard → **"Settings"** (sag side)
2. **"Environment"** → **"Add Environment Variable"**

```
KEY: BOT_TOKEN
VALUE: 8549372439:AAF7iKcu5nBQkKbmOgUy3unOhTrO-taiio4

KEY: ADMIN_ID
VALUE: 7047247308

KEY: GROUP_ID
VALUE: -1003630416366
```

**Save qilingmi** → Service restart bo'ladi

### 5️⃣ Deploy!
- **"Deploy"** button bosing
- Status: "Building..." → "Deploying..." → "Live"
- ~2-3 daqiqa kutngmi

---

## ✅ TEST QILISH

### Telegram'da Test
1. Bot'ga `/start` yuboring
2. Response bo'lsa = **SUCCESS!** ✅
3. No response = Check logs

### Logs Ko'rish
1. Render Dashboard → **cargo-bot**
2. **"Logs"** tab
3. Qizil error yoki green "Bot ishga tushdi..."?

---

## 🔄 GIT UPDATES (Kodni Yangilash)

Agar code'ni o'zgartirsangiz:

```powershell
# Local'da o'zgartiringmi
# Masalan: bot.py'ni edit

# Git push
git add .
git commit -m "Fix bug in handler"
git push origin main

# Render avtomatik redeploy qiladi! 🚀
# (15-30 soniyada)
```

---

## 💤 24/7 ACTIVE BO'LISHI UCHUN

### Problem: Free Plan Inactive Timeout
- **Issue**: 15 daqiqa message bo'lmasa, bot "sleep" mode'ga o'tadi
- **Solution 1**: Starter Plan ($7/month) → 24/7 guarantee
- **Solution 2**: Keep-alive script (murakkab)

### ✅ TAVSIYA: Starter Plan
```
$7/month = 100% uptime guarantee
24/7 always active ✅
24 saat support
```

Free plan ishlashcha:
```
~95% uptime
Har 15 min activity kerak
```

---

## 🚨 AGAR XATO BO'LSA

### "Build failed"
```
1. Render Logs ko'ring
2. requirements.txt to'g'ri ekanini tekshiring
3. Python compatibility masalasi?
```

### "Service keeps restarting"
```
1. Out of memory error?
2. Starter plan'ga upgrade qiling
3. Database cleanup
```

### "Bot doesn't respond"
```
1. BOT_TOKEN to'g'ri ekanini tekshiring (.env)
2. Internet connection?
3. Render service "Live" ekanini tekshiring
```

### "Cannot push to GitHub"
```
1. git config email/name to'g'ri?
2. GitHub token generate qiling (Settings → Developer)
3. Credential cache clear: git credential-manager erase https://github.com
```

---

## 📊 MONITORING

### Render Logs Oqish
```
[OK] Bot ishga tushdi...           ← Bot started
[INFO] Admin ID: 7047247308        ← Config loaded
Polling boshlanmoqda... (24/7)      ← Bot active
```

**Red errors?** Debug qiling!

---

## 🎯 CHECKLIST

- [ ] GitHub account yaratildi
- [ ] Cargo bot repository GitHub'da
- [ ] Git push qilindi (local → GitHub)
- [ ] Render account yaratildi
- [ ] Service connected
- [ ] Environment variables o'rnatildi
- [ ] Deploy qilindi
- [ ] Logs "Live" ko'rsatadi
- [ ] Telegram'da `/start` test qilindi ✅
- [ ] Bot javob bermoqda

---

## 🎉 TAYYOR!

**Bot endi 24/7 Render.com'da ISHLAMOQDA!** 🚀

**Istalgan joydan Telegram'da bot bilan sohlanishing mumkin!**

---

## 💡 FOYDALANISH

### Regular users:
```
/start → Main menu
📦 Yukni jo'natish → Send shipment
🔎 Yukni tekshirish → Check status
👤 Mening yuklarim → My shipments
```

### Admin panel:
```
⚙️ Admin panel → Admin menu (7047247308 uchun)
📊 Statistika → Stats
📋 Barcha yuklarni ko'rish → All shipments
📥 CSV ga eksport → Export to Excel
```

---

## 📞 HELP

**Render Support**: https://support.render.com
**Telegram Bot Docs**: https://core.telegram.org/bots
**aiogram Docs**: https://docs.aiogram.dev

---

## ✨ TIPS

1. **Logs monitor qiling** - Problemalarni chal ko'rish
2. **Git commits tuzish** - Kodni track qiling
3. **Environment variables safe** - .env'ni GitHub'ga push qilmang
4. **Starter plan** - Ko'p pul emas, 100% ishonch bor

---

**TAYYOR! MUVAFFAQIYAT!** 🎊
