# 🚀 Render.com'da Bot Deploy Qilish (24/7 ACTIVE)

## 📋 Tayyorlik

### 1. GitHub'da Repository Yaratish
```bash
git init
git add .
git commit -m "Cargo Bot - Render deploy"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/cargo_bot.git
git push -u origin main
```

### 2. Render.com'da Account Yaratish
- https://render.com ga o'ting
- GitHub bilan login qiling
- "New" → "Web Service" yoki "Background Worker"

---

## 🔧 Deployment Steps (Render'da)

### Step 1: Repository Ulash
1. Render.com'da **Dashboard** → **"New"** → **"Web Service"**
2. **"Connect a repository"** → GitHub'ni tanlang
3. `cargo_bot` repository'ni tanlang
4. **"Connect"** bosing

### Step 2: Service Sozlash
| Sozlama | Qiymat |
|---------|--------|
| **Name** | cargo-bot |
| **Environment** | Python 3 |
| **Region** | Frankfurt (yoki eng yaqin) |
| **Branch** | main |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python bot.py` |
| **Plan** | Free (yoki Starter) |

### Step 3: Environment Variables
**"Environment"** → **"Add Environment Variables"**:
```
BOT_TOKEN = 8549372439:AAF7iKcu5nBQkKbmOgUy3unOhTrO-taiio4
ADMIN_ID = 7047247308
GROUP_ID = -1003630416366
```

**"Deploy"** bosing! 🎉

---

## ✅ 24/7 ACTIVE BO'LISHI UCHUN

### Problem: Render Free Plan'da inactivity
- **Timeout**: 15 daqiqadan ko'p inaktivlik bo'lsa, service o'chadi
- **Solution**: "Ping" bilan active qolish

### ✅ SOLUTION 1: Paid Plan (Tavsiya)
```
Starter Plan: $7/month
- 24/7 active
- No inactivity timeout
- Always running ✅
```

### ✅ SOLUTION 2: Free Plan + Keep-Alive (Murakkab)
Agar free ishlatsangiz, har 14 daqiqada "ping" yuborishingiz kerak:

**keep_alive.py** yarating:
```python
import requests
import os
import asyncio
from datetime import datetime

RENDER_URL = os.getenv("RENDER_URL")  # Render service URL

async def keep_alive():
    """Har 14 daqiqada Render'ga ping yuborish"""
    while True:
        try:
            if RENDER_URL:
                response = requests.get(RENDER_URL, timeout=5)
                print(f"[{datetime.now()}] Keep-alive ping: {response.status_code}")
        except Exception as e:
            print(f"[{datetime.now()}] Keep-alive error: {e}")
        
        # 14 daqiqa kutish
        await asyncio.sleep(14 * 60)

# bot.py'da qo'shish
# asyncio.create_task(keep_alive()) 
```

---

## 🔍 Status Tekshirish

### Render Dashboard'da:
1. **Service** → **cargo-bot** 
2. **"Logs"** tab → Real-time logs ko'ring
3. **Status**: "Live" bo'lishi kerak ✅

### Bot Tekshirish:
Telegram'da bot'ga `/start` yuboring:
```
✅ Bot javob bersa = Deployed! 🎉
❌ No response = Check logs
```

---

## 📊 Monitoring

### Logs Ko'rish:
```
Render Dashboard → cargo-bot → Logs
```

### Free Plan Limit:
- **Runtime**: 750 soat/month (≈ 24/7 uchun yetarli)
- **Downtime**: Har oyning eng kam 30 xotirasiz saat bo'ladi
- **Recommendation**: Starter Plan ($7/month) = Guaranteed uptime

---

## 🚨 Agar Service O'chib Qolsa

### Problem: "Instance Restarting"
**Solution**:
1. Render Dashboard → **Settings**
2. **Auto-Deploy** = ON
3. GitHub Push → Automatic redeploy

### Problem: "Out of Memory"
**Solution**:
1. Database cleanup: `cargo.db` o'chirib tashlash
2. SQLite → PostgreSQL'ga o'tish (free tier mavjud)

---

## 💳 Narxlar

| Plan | Narx | Uptime | Status |
|------|------|--------|--------|
| **Free** | $0/month | ~95% | ⚠️ Inactive timeout |
| **Starter** | $7/month | 99.9% ✅ | ✅ Tavsiya |
| **Standard** | $25/month | 99.99% | Pro uchun |

---

## 🎯 OXIRGI QADAM: Deploy Qilish

```bash
# 1. Local test qilib ko'ring
python bot.py

# 2. GitHub'ga push qilib yuboring
git push origin main

# 3. Render Dashboard'da "Deploy" bosing
# Service rebuild bo'ladi...

# 4. Logs ko'ring va bot ishga tushishini tekshiring
# Telegram'da /start yuboring

✅ TAYYOR! Bot 24/7 ISHLAMOQDA! 🚀
```

---

## 🔐 Database Masalasi

### Problem: SQLite Render'da
- **Issue**: Boshqa service'lar bazani o'qdshi kerak bo'lsa, xato boladi
- **Solution**: PostgreSQL'ga o'tish (Render bepul database beradi)

### PostgreSQL Setup (Qo'shimcha):
```yaml
# render.yaml'da qo'shish:
databases:
  - name: cargo-db
    engine: postgres
    plan: free
```

---

## 📞 Muammolar

| Muammo | Sabab | Yechim |
|--------|-------|--------|
| Bot javob bermilyapti | Deployment failed | Logs ko'ring |
| "500 error" | Database error | `.env` tekshiring |
| Service restarts | Out of memory | Free → Starter plan |
| "cannot find module" | requirements.txt xato | Tekshiring |

---

## ✅ CHECKLIST

- [ ] GitHub'da repository yaratildi
- [ ] Render.com account yaratildi
- [ ] Service ulandi va deploy qilindi
- [ ] Environment variables o'rnatildi
- [ ] Logs ko'rinyapti
- [ ] Telegram'da `/start` test qilindi
- [ ] Bot javob bermoqda ✅

---

## 🎉 TAYYOR!

Bot endi 24/7 Render.com'da ishlamoqda! 

**Istalgan joydan Telegram'da bot bilan sohlanishi mumkin** 🚀
