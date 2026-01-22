#!/usr/bin/env python3
"""
Bot ma'lumotlarini tekshirish scripti
"""
import os
import sqlite3
from pathlib import Path

DB_NAME = "cargo.db"

def check_database():
    """Database'ni tekshirish"""
    print("🔍 Database'ni tekshiriyapman...\n")
    
    if not Path(DB_NAME).exists():
        print(f"❌ {DB_NAME} topilmadi!")
        print("   Bot birinchi marta ishga tushganda avtomatik yaratiladi.")
        return
    
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    
    # Table strukturi
    cur.execute("PRAGMA table_info(shipments)")
    columns = cur.fetchall()
    
    print("✅ Database mavjud!")
    print(f"\n📊 Jadvaldagi ustunlar ({len(columns)} ta):")
    for col in columns:
        print(f"   - {col[1]} ({col[2]})")
    
    # Ma'lumotlar soni
    cur.execute("SELECT COUNT(*) FROM shipments")
    count = cur.fetchone()[0]
    print(f"\n📦 Saqlangan yuklarning soni: {count} ta")
    
    # Misol ma'lumotlar
    if count > 0:
        cur.execute("SELECT id, sender_name, receiver_name, payment_status FROM shipments LIMIT 3")
        rows = cur.fetchall()
        print("\n📋 Oxirgi 3 ta yuk:")
        for row in rows:
            print(f"   {row[0]}: {row[1]} → {row[2]} (Tulov: {row[3]})")
    
    conn.close()

def check_env():
    """Environment variables'ni tekshirish"""
    print("\n\n🔐 Environment variables:")
    
    if not Path(".env").exists():
        print("❌ .env fayli topilmadi!")
        return
    
    print("✅ .env fayli mavjud")
    
    bot_token = os.getenv("BOT_TOKEN", "").strip('"')
    admin_id = os.getenv("ADMIN_ID", "0")
    
    if bot_token:
        token_preview = bot_token[:20] + "..." if len(bot_token) > 20 else bot_token
        print(f"   BOT_TOKEN: {token_preview} ✅")
    else:
        print("   BOT_TOKEN: ❌ Topilmadi!")
    
    if admin_id and admin_id != "0" and admin_id != "YOUR_TELEGRAM_ID_HERE":
        print(f"   ADMIN_ID: {admin_id} ✅")
    else:
        print(f"   ADMIN_ID: ❌ O'rnatilmagan! (.env'da yzgartiring)")

def check_dependencies():
    """Kutub o'rnatishni tekshirish"""
    print("\n\n📦 Kutublar:")
    
    dependencies = {
        'aiogram': 'Telegram bot framework',
        'dotenv': 'Environment variables',
        'sqlite3': 'Database (built-in)',
        'csv': 'CSV export (built-in)',
    }
    
    for lib, desc in dependencies.items():
        try:
            __import__(lib)
            print(f"   ✅ {lib} - {desc}")
        except ImportError:
            print(f"   ❌ {lib} - {desc}")

def main():
    print("=" * 50)
    print("🤖 CARGO BOT - TEKSHIRISH")
    print("=" * 50 + "\n")
    
    check_database()
    check_env()
    check_dependencies()
    
    print("\n" + "=" * 50)
    print("✅ TEKSHIRISH TUGADI")
    print("=" * 50)

if __name__ == "__main__":
    main()
