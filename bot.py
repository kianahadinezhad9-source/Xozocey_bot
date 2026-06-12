import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    link = f"https://t.me/xozocey_bot?start={user_id}"

    keyboard = [
        [InlineKeyboardButton("📩 لینک ناشناس من", url=link)],
        [InlineKeyboardButton("❓ راهنما", callback_data="help")]
    ]

    await update.message.reply_text(
        "سلام به ربات سوزوکی 😎",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def help_btn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.callback_query.answer()
    await update.callback_query.message.reply_text("راهنما: لینکتو بفرست و پیام ناشناس بگیر")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(help_btn, pattern="help"))

app.run_polling()
