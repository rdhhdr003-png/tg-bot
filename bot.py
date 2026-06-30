from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

# ================= CONFIG =================

TOKEN = "8868748793:AAHcRr5S9O9b22414MRtF-fVJnctE4c22I8"

FORCE_CHANNELS = ["@raftaarEMPIRE"]
GROUP = "@raftaarGC"

FOLDER_LINK = "https://t.me/addlist/9QgPZjmtXSw5YjU1"
BOT_USERNAME = "premiumA1corn_bot"

WELCOME_IMAGE = "https://kommodo.ai/i/NsyRTDFZWBCRZVyUio9k"

# ================= FILE ID SYSTEM =================
# 👉 yaha sirf FILE IDs paste karni hai (no mp4 files needed)

VIDEOS = [
    "BAACAgUAAxkBAAP2akO6r5ctXrdSoJUs6AJwRDfcMVEAAqIjAAKd3SBWLYxHTdP_p5Q8BA",
    "BAACAgUAAxkBAAP6akO6x-QTZvawgK7ifF7fAaEJ-P4AAqMjAAKd3SBWEZFxYVFIo7c8BA",
    "BAACAgUAAxkBAAP-akO7dtcKmT8BOR1ytiAM22ngCXsAAqUjAAKd3SBWQEpQi_mDUf48BA",
    "BAACAgUAAxkBAAIBAAFqQ7ulx98Vi8N2-m66m4MtSFZKjgACpiMAAp3dIFaw-qdr1MDQvTwE"
]

PREMIUM_VIDEO = "BAACAgUAAxkBAAIBAmpDu-16usV9fJu2E5EL10gSgs_xAAKoIwACnd0gVvNNyYZ2sHQOPAQ"

# ================= REF SYSTEM =================

ref_db = {}

def get_ref(uid):
    return ref_db.get(uid, 0)

# ================= SEND VIDEO =================

async def send_video(file_id, chat_id, context):
    try:
        await context.bot.send_video(chat_id=chat_id, video=file_id)
    except:
        pass

# ================= START =================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user

    keyboard = [
        [
            InlineKeyboardButton("🟦 JOIN EMPIRE", url="https://t.me/raftaarEMPIRE"),
            InlineKeyboardButton("🟦 JOIN VIP", url="https://t.me/+MLn3pEQ7PZo2N2Y9")
        ],
        [
            InlineKeyboardButton("👥 GROUP", url="https://t.me/raftaarGC"),
            InlineKeyboardButton("📂 FOLDER", url=FOLDER_LINK)
        ],
        [
            InlineKeyboardButton("⚡ VERIFY ACCESS", callback_data="verify")
        ]
    ]

    await update.message.reply_photo(
        photo=WELCOME_IMAGE,
        caption=f"🔥 WELCOME {user.first_name}\n\n⚡ VERIFY TO UNLOCK CONTENT",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ================= VERIFY =================

async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    uid = query.from_user.id
    msg = await query.message.reply_text("🔍 Checking membership...")

    ok = True

    for ch in FORCE_CHANNELS:
        try:
            member = await context.bot.get_chat_member(ch, uid)
            if member.status not in ["member", "administrator", "creator"]:
                ok = False
        except:
            ok = False

    try:
        g = await context.bot.get_chat_member(GROUP, uid)
        if g.status not in ["member", "administrator", "creator"]:
            ok = False
    except:
        ok = False

    if ok:
        await msg.edit_text("🔥 ACCESS GRANTED ⚡")

        await query.message.reply_text("📤 Sending content...")

        for v in VIDEOS:
            await send_video(v, query.message.chat.id, context)

        keyboard = ReplyKeyboardMarkup(
            [["POPULAR MODEL", "CP/PORN"], ["TODAY MMS"], ["🎁 REFER"]],
            resize_keyboard=True
        )

        await query.message.reply_text(
            "🎬 PREMIUM UNLOCKED",
            reply_markup=keyboard
        )
    else:
        await msg.edit_text("❌ JOIN REQUIRED CHANNELS")

# ================= CONTENT =================

async def content(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    uid = update.message.from_user.id

    if text == "🎁 REFER":
        ref_link = f"https://t.me/{BOT_USERNAME}?start={uid}"

        if get_ref(uid) >= 3:
            await update.message.reply_text("🔥 PREMIUM UNLOCKED")
            await send_video(PREMIUM_VIDEO, update.message.chat.id, context)
        else:
            await update.message.reply_text(
                f"🔗 REFER LINK:\n{ref_link}\n📊 PROGRESS: {get_ref(uid)}/3"
            )

# ================= RUN (RENDER FIXED) =================

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(verify, pattern="verify"))
    app.add_handler(MessageHandler(filters.TEXT, content))

    print("🔥 RAFTAAR FILE-ID BOT RUNNING 24/7...")

    app.run_polling(drop_pending_updates=True)