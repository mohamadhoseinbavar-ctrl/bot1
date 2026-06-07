import telebot
import sqlite3

TOKEN = "8719720635:AAFqc91VNdFtOszkWE_E4Ztkinvv5DfNHds"
bot = telebot.TeleBot(TOKEN)

# اتصال به دیتابیس
conn = sqlite3.connect("bot.db", check_same_thread=False)
cursor = conn.cursor()

# ساخت جدول‌ها
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    has_received INTEGER DEFAULT 0
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS configs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    config TEXT,
    used INTEGER DEFAULT 0
)
""")

conn.commit()


@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.chat.id

    cursor.execute("INSERT OR IGNORE INTO users (user_id) VALUES (?)", (user_id,))
    conn.commit()

    bot.send_message(user_id, "بات فعال شد ✅")


bot.infinity_polling()