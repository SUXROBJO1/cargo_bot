#!/usr/bin/env python3
"""
Webhook'ni delete qilish va bot'ni ishga tushirish
"""
import asyncio
from aiogram import Bot
from dotenv import load_dotenv
import os

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def delete_webhook():
    bot = Bot(BOT_TOKEN)
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        print("✅ Webhook deleted!")
    except Exception as e:
        print(f"⚠️  Webhook delete error: {e}")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(delete_webhook())
