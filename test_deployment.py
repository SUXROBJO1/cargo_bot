#!/usr/bin/env python3
"""
Test script - bot va dependencies'ni tekshiring
"""
import sys
import os
import sqlite3
from pathlib import Path

print("=" * 50)
print("🔍 CARGO BOT - DEPLOYMENT CHECK")
print("=" * 50)

# 1. Python version
print("\n✓ Python Version:")
print(f"  {sys.version}")

# 2. .env file
print("\n✓ .env Configuration:")
from dotenv import load_dotenv
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")
GROUP_ID = os.getenv("GROUP_ID")

print(f"  BOT_TOKEN: {'✅ Present' if BOT_TOKEN else '❌ Missing'}")
print(f"  ADMIN_ID: {'✅ Present' if ADMIN_ID else '❌ Missing'}")
print(f"  GROUP_ID: {'✅ Present' if GROUP_ID else '❌ Missing'}")

# 3. Dependencies
print("\n✓ Required Packages:")
packages = {
    "aiogram": "aiogram 3.7.0+",
    "python_dotenv": "python-dotenv",
    "aiohttp": "aiohttp",
    "sqlite3": "sqlite3 (builtin)"
}

for package, display in packages.items():
    try:
        __import__(package)
        print(f"  ✅ {display}")
    except ImportError:
        print(f"  ❌ {display} - INSTALL: pip install {display.split()[0]}")

# 4. Database
print("\n✓ Database:")
db_file = Path("cargo.db")
if db_file.exists():
    print(f"  ✅ cargo.db exists ({db_file.stat().st_size} bytes)")
    try:
        conn = sqlite3.connect("cargo.db")
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cur.fetchall()
        print(f"  ✅ Tables: {[t[0] for t in tables]}")
        conn.close()
    except Exception as e:
        print(f"  ❌ Database error: {e}")
else:
    print(f"  ℹ️  cargo.db not found (will be created on first run)")

# 5. Files
print("\n✓ Required Files:")
required_files = [
    "bot.py",
    "requirements.txt",
    ".env",
    ".env.example"
]

for file in required_files:
    if Path(file).exists():
        print(f"  ✅ {file}")
    else:
        print(f"  ❌ {file} - MISSING!")

# 6. Deployment files
print("\n✓ Deployment Files (Render):")
deployment_files = [
    "Procfile",
    "runtime.txt",
    "render.yaml",
    ".gitignore"
]

for file in deployment_files:
    if Path(file).exists():
        print(f"  ✅ {file}")
    else:
        print(f"  ⚠️  {file} - Not found (optional)")

# 7. Summary
print("\n" + "=" * 50)
print("📊 SUMMARY")
print("=" * 50)

all_good = (BOT_TOKEN and ADMIN_ID and Path("bot.py").exists())

if all_good:
    print("✅ Bot is ready for deployment!")
    print("\nNext steps:")
    print("  1. Local test: python bot.py")
    print("  2. Push to GitHub: git push origin main")
    print("  3. Deploy to Render: https://render.com")
else:
    print("❌ Fix the issues above before deploying!")
    print("\nRequired:")
    print("  - .env with BOT_TOKEN and ADMIN_ID")
    print("  - bot.py file")
    print("  - requirements.txt")

print("\n" + "=" * 50)
