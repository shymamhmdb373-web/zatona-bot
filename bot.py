from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8980132180:AAEdwsM_RdznQUdXcR8LKi7hKnDtZqpfGoU"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⚛️ فيزياء", callback_data="physics")],
        [InlineKeyboardButton("💻 حاسب آلي", callback_data="computer")],
        [InlineKeyboardButton("📐 رياضيات", callback_data="math")],
        [InlineKeyboardButton("🧪 كيمياء", callback_data="chemistry")],
        [InlineKeyboardButton("⚙️ ميكانيكا", callback_data="mechanics")],
        [InlineKeyboardButton("👥 قضايا اجتماعية", callback_data="social")],
    ]
    await update.message.reply_text("🫒 أهلا بيك في زتونة الكلية 📚\nاختار المادة:", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    back_keyboard = [
        [InlineKeyboardButton("⚛️ فيزياء", callback_data="physics")],
        [InlineKeyboardButton("💻 حاسب آلي", callback_data="computer")],
        [InlineKeyboardButton("📐 رياضيات", callback_data="math")],
        [InlineKeyboardButton("🧪 كيمياء", callback_data="chemistry")],
        [InlineKeyboardButton("⚙️ ميكانيكا", callback_data="mechanics")],
        [InlineKeyboardButton("👥 قضايا اجتماعية", callback_data="social")],
    ]
    if query.data == "physics":
        keyboard = [
            [InlineKeyboardButton("📝 تلخيصات", url="https://drive.google.com/drive/folders/1nAgr_oScPZQ9xGHPGav-wq5kxPKJNrF")],
            [InlineKeyboardButton("📖 الكتاب", url="https://drive.google.com/drive/folders/1MbGD6PJYJA0-9eb9Dp_sOjVMA7UV3cIx")],
            [InlineKeyboardButton("📝 امتحانات", url="https://drive.google.com/drive/folders/1ad3N0DwTDD2xSSC2lpbQFiDhkikeG8DG")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back")],
        ]
        await query.edit_message_text("⚛️ فيزياء - اختار القسم:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "computer":
        keyboard = [
            [InlineKeyboardButton("📖 محاضرات", url="https://drive.google.com/drive/folders/1pgZy0AWcikM8ndkQHZ3DO6gr6TQDIA9W")],
            [InlineKeyboardButton("📝 تلخيصات", url="https://drive.google.com/drive/folders/1GPRvOlevDkuy8QfYqbr7scsmC8bRva_o")],
            [InlineKeyboardButton("🔥 مراجعة فاينل", url="https://drive.google.com/drive/folders/1_qBx7l7dSXRmHYHsAzmCz0KDKxzOIjBP")],
            [InlineKeyboardButton("📝 امتحانات", url="https://drive.google.com/drive/folders/1JYOtgtmErJh4-CpOLVVHnUhEbM__hBTe")],
            [InlineKeyboardButton("✍️ اسايمنت", url="https://drive.google.com/drive/folders/1SiqcVKyKt3xOO3FBT_g0ZtChyFSwaxcR")],
            [InlineKeyboardButton("🗒️ الملاحظات", url="https://drive.google.com/drive/folders/1oMeNBSP1IUZh_ruY9T_sA2g8TFWWyTDk")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back")],
        ]
        await query.edit_message_text("💻 حاسب آلي - اختار القسم:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "math":
        keyboard = [
            [InlineKeyboardButton("📖 المحاضرات", url="https://drive.google.com/drive/folders/13xaniuhzT_4LPjSSe7gRK1xS58tQbdhi")],
            [InlineKeyboardButton("📝 تلخيصات", url="https://drive.google.com/drive/folders/12buh_r7JqL0Zw1X7d0nTdpGi35FIAA82")],
            [InlineKeyboardButton("📖 الكتاب", url="https://drive.google.com/drive/folders/12Z-GJ--11PCR6Bbc0MJ2VO25hRwjBa9t")],
            [InlineKeyboardButton("📋 السكاشن", url="https://drive.google.com/drive/folders/14GcQ2Y99VXTFBMcqc3MpcYPqTQ1ls-JZ")],
            [InlineKeyboardButton("📄 الشيتات + الحل", url="https://drive.google.com/drive/folders/13DmFMDR0C-Yu3fqZs8Cx4aK_dki4DQEg")],
            [InlineKeyboardButton("🔥 الفاينل", url="https://drive.google.com/drive/folders/1NIyxA_MZf_5pz-7vQRPmtJZXT3_bP6Nr")],
            [InlineKeyboardButton("📝 امتحانات", url="https://drive.google.com/drive/folders/1quASqBVRA47C_tO9sVZAM-JjGX6JMEPm")],
            [InlineKeyboardButton("📚 اسئلة سنوات سابقة", url="https://drive.google.com/drive/folders/1cMAgxUPJOZxDNRGzFUg8OqorLyZkTFHj")],
            [InlineKeyboardButton("👩‍🏫 اسئلة محاضرة د. منال", url="https://drive.google.com/drive/folders/1O2i1GvHo31Ftht4DN8V-kQm7pMSx6PH7")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back")],
        ]
        await query.edit_message_text("📐 رياضيات - اختار القسم:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "chemistry":
        keyboard = [
            [InlineKeyboardButton("📖 المحاضرات", url="https://drive.google.com/drive/folders/1m_rdB33mr9hg2tVUJmGd5ITDcHv7YaFO")],
            [InlineKeyboardButton("📝 تلخيصات", url="https://drive.google.com/drive/folders/1yAxSZLTt0e63IwM5i_feLv3HHvzthWOJ")],
            [InlineKeyboardButton("📖 الكتاب", url="https://drive.google.com/drive/folders/1N_8Q3DJx0JNT_2qFAqVKJtVqk-B1DJzq")],
            [InlineKeyboardButton("🧪 السكاشن + التجارب", url="https://drive.google.com/drive/folders/18U1PjdGY6-Etn3hwU3yj_ZMK9AHrpX9J")],
            [InlineKeyboardButton("📝 امتحانات", url="https://drive.google.com/drive/folders/1ZJ96oqIROaDl4jAEn204o3l_cV5D3r7f")],
            [InlineKeyboardButton("🏗️ الاسمنت + الحل", url="https://drive.google.com/drive/folders/18Dl2zICSOsC3mi-vG-sMtlPG8BX-qNDB")],
            [InlineKeyboardButton("📚 نظري", url="https://drive.google.com/drive/folders/1ZdFuxdWF9VrEZ3VYFF3jW5p5VewQBXBu")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back")],
        ]
        await query.edit_message_text("🧪 كيمياء - اختار القسم:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "mechanics":
        keyboard = [
            [InlineKeyboardButton("📖 الكتاب", url="https://drive.google.com/drive/folders/1nBD93Tvm01xU1i1EsREZ-E3qeW-2e6L3")],
            [InlineKeyboardButton("📖 المحاضرات والسكاشن", url="https://drive.google.com/drive/folders/1lCeBN64o_ulVI_2fMIv0OZwJaUPXhrbi")],
            [InlineKeyboardButton("📝 التلخيصات", url="https://drive.google.com/drive/folders/1BSmgng5JLKMawl8lrTZGPZpi3Mmw4Ekm")],
            [InlineKeyboardButton("📝 امتحانات", url="https://drive.google.com/drive/folders/1W56J--8stzK5ZmOL2CSIoIcaWhABQnLa")],
            [InlineKeyboardButton("📚 اسئلة السنين السابقة", url="https://drive.google.com/drive/folders/1qN3psqvpnJX9gXTBTZCS1V9-YtqOO9z6")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back")],
        ]
        await query.edit_message_text("⚙️ ميكانيكا - اختار القسم:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "social":
        keyboard = [
            [InlineKeyboardButton("📄 Pdf المادة", url="https://drive.google.com/drive/folders/1Q6_P9buIDYfFxUTg_9s1Qi36DdBFeDLg")],
            [InlineKeyboardButton("📝 امتحان سنة سابقة", url="https://drive.google.com/drive/folders/1aAAcNjwHJ6IhqWUORTI1A6cGsprrEZIy")],
            [InlineKeyboardButton("🏡 قضية مواطنة", url="https://drive.google.com/file/d/1gUc4I07QjI-DiHSKmFSnoRgw98KEJR4R/view?usp=drivesdk")],
            [InlineKeyboardButton("🌍 قضية عولمة", url="https://drive.google.com/file/d/1Yj3BY-0vAt2MzCx-sy520mVDgC7Q-K1l/view?usp=drivesdk")],
            [InlineKeyboardButton("👨‍👩‍👧 القضية السكانية", url="https://drive.google.com/file/d/1Zf6jOHbsONRSdta9HGaZjkZzrbKTNW1A/view?usp=drivesdk")],
            [InlineKeyboardButton("🚫 العنف ضد المرأة", url="https://drive.google.com/file/d/1oYiiQ7NVG4UyakLlQI-hxSOrMoexXk1O/view?usp=drivesdk")],
            [InlineKeyboardButton("🤝 التسامح وقبول الآخرين", url="https://drive.google.com/file/d/1hzMgc-Zr71OEda6lNKIDrVDX7iLJHCc9/view?usp=drivesdk")],
            [InlineKeyboardButton("🔙 رجوع", callback_data="back")],
        ]
        await query.edit_message_text("👥 قضايا اجتماعية - اختار القسم:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "back":
        await query.edit_message_text("🫒 أهلا بيك في زتونة الكلية 📚\nاختار المادة:", reply_markup=InlineKeyboardMarkup(back_keyboard))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
print("البوت شغال...")
app.run_polling()
