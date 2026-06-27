import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💰 فحص الرصيد", callback_data='balance')],
        [InlineKeyboardButton("📤 تحويل", callback_data='send')],
        [InlineKeyboardButton("📞 تواصل معنا", callback_data='contact')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('اهلا فيك ببوت شام كاش 👇', reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'balance':
        await query.edit_message_text(text="رصيدك الحالي: 0 SYP")
    elif query.data == 'send':
        await query.edit_message_text(text="اكتب المبلغ والرقم يلي بدك تحوللو")
    elif query.data == 'contact':
        await query.edit_message_text(text="تواصل مع @admin")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
