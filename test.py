import logging
import asyncio
import sqlite3
import urllib.parse
import random
import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ChatJoinRequestHandler,
    Defaults
)
from telegram.constants import ParseMode
from telegram.error import Forbidden, BadRequest, TimedOut



TOKEN = "8471621524:AAEGGtvA3SON57q0Q_xch-5JhBoMzx2ptoc"  
ADMIN_ID = 8251988999           
DB_NAME = "bot_data.db"

#kunalBkl

DEFAULT_START_TEXT = (
    "<b>Daily new content uploaded 🥺</b>\n"
    "Direct P#rn Video Channel 🌸\n"
    "For Leaks Content Lovers 😋\n\n"
    "<b>Sn#p, Pure leak Content 😙 51000+ rare le#ks ever....</b>\n"
    "Influencers leaks - 4100+ videos\n\n"
    "🎀 Just pay and get entry... Direct video No Link - No Ads Sh#t 🔥\n"
    "Validity :- Lifetime🔥 Click on get premium to join 🥳"
)
# Set to None initially to prevent "Wrong File ID" error on fresh start
DEFAULT_START_IMG = None 
DEFAULT_UPI = "8827726616@omni"
DEFAULT_DEMO = "https://t.me/gjsrinayii"

STRINGS = {
    'en': {
        'get_premium': "💎 𝐆𝐄𝐓 𝐏𝐑𝐄𝐌𝐈𝐔𝐌",
        'view_demo': "🎥 𝐕𝐈𝐄𝐖 𝐃𝐄𝐌𝐎",
        'howto': "🦅 𝐇𝐎𝐖 𝐓𝐎 𝐆𝐄𝐓 𝐏𝐑𝐄𝐌𝐈𝐔𝐌",
        'choose_plan': "👇 <b>CHOOSE YOUR PLAN:</b>",
        'plan_expired': "⚠️ Plan expired or removed.",
        'pay_btn': "✅ 𝐈 𝐇𝐀𝐕𝐄 𝐏𝐀𝐈𝐃",
        'pay_caption': (
            "⚡ <b>PAYMENT GATEWAY</b>\n\n"
            "📛 <b>Plan:</b> {name}\n"
            "💵 <b>Amount:</b> ₹{price}\n\n"
            "1️⃣ <b>Scan QR Code</b>\n"
            "2️⃣ <b>Pay using UPI</b>\n"
            "3️⃣ <b>Click button below</b>"
        ),
        'send_ss': "📸 <b>SEND SCREENSHOT NOW</b>\n\nUpload payment proof for <b>₹{amount}</b>.",
        'steps': "🦅 <b>STEPS:</b>\n\n1. Get Premium\n2. Select Plan\n3. Pay\n4. Send Screenshot",
        'verifying': "✅ <b>Verifying...</b> Link will be sent shortly.",
        'approved': "🎉 <b>APPROVED!</b>\n\n👇 <b>Join Here:</b>\n{link}\n\n⚠️ <b>Request to join, I will accept instantly.</b>",
        'rejected': "❌ <b>Payment Rejected.</b>",
        'welcome': "❤️ <b>Welcome!</b>",
        'locked': "🔒 <b>Premium Only.</b>",
        'select_lang': "👋 <b>Welcome! Please select your language:</b>\n\n👋 <b>नमस्ते! कृपया अपनी भाषा चुनें:</b>",
        'broadcast_msg': "🦅 <b>𝐀 𝐔𝐒𝐄𝐑 𝐉𝐔𝐒𝐓 𝐏𝐔𝐑𝐂𝐇𝐀𝐒𝐄𝐃 𝐏𝐑𝐄𝐌𝐈𝐔𝐌 ✅</b>\n\n🚨 <b>𝐃𝐎𝐍'𝐓 𝐖𝐀𝐈𝐓 𝐁𝐔𝐘 𝐍𝐎𝐖</b> 🚨"
    },
    'hi': {
        'get_premium': "💎 <b>प्रीमियम खरीदें</b>",
        'view_demo': "🎥 <b>डेमो देखें</b>",
        'howto': "🦅 <b>कैसे खरीदें?</b>",
        'choose_plan': "👇 <b>अपना प्लान चुनें:</b>",
        'plan_expired': "⚠️ <b>यह प्लान उपलब्ध नहीं है।</b>",
        'pay_btn': "✅ <b>मैंने पेमेंट कर दिया है</b>",
        'pay_caption': (
            "⚡ <b>पेमेंट गेटवे</b>\n\n"
            "📛 <b>प्लान:</b> {name}\n"
            "💵 <b>राशि:</b> ₹{price}\n\n"
            "1️⃣ <b>QR कोड स्कैन करें</b>\n"
            "2️⃣ <b>UPI से पेमेंट करें</b>\n"
            "3️⃣ <b>नीचे दिए गए बटन पर क्लिक करें</b>"
        ),
        'send_ss': "📸 <b>स्क्रीनशॉट भेजें</b>\n\nकृपया <b>₹{amount}</b> का पेमेंट प्रूफ अपलोड करें।",
        'steps': "🦅 <b>तरीका:</b>\n\n1. <b>प्रीमियम खरीदें</b> पर क्लिक करें\n2. प्लान चुनें\n3. पेमेंट करें\n4. स्क्रीनशॉट भेजें",
        'verifying': "✅ <b>जाँच हो रही है...</b> लिंक जल्द ही भेजा जाएगा।",
        'approved': "🎉 <b>स्वीकृत!</b>\n\n👇 <b>यहाँ शामिल हों:</b>\n{link}\n\n⚠️ <b>ज्वाइन रिक्वेस्ट भेजें, मैं तुरंत स्वीकार कर लूँगा।</b>",
        'rejected': "❌ <b>पेमेंट अस्वीकार कर दिया गया।</b>",
        'welcome': "❤️ <b>स्वागत है!</b>",
        'locked': "🔒 <b>केवल प्रीमियम सदस्यों के लिए।</b>",
        'select_lang': "👋 <b>Welcome! Please select your language:</b>\n\n👋 <b>नमस्ते! कृपया अपनी भाषा चुनें:</b>",
        'broadcast_msg': "🦅 <b>अभी एक यूजर ने प्रीमियम खरीदा है ✅</b>\n\n🚨 <b>इंतजार न करें, अभी खरीदें</b> 🚨"
    }
}

# Logging
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("telegram").setLevel(logging.WARNING)

# ================= DATABASE & CACHE =================

CACHE = {
    "users": set(),     
    "lang": {},          
    "approved": set(),
    "plans": {},
    "config": {
        "start_text": DEFAULT_START_TEXT,
        "start_img": DEFAULT_START_IMG,
        "upi": DEFAULT_UPI,
        "demo_link": DEFAULT_DEMO
    }
}

async def run_sql(query, args=(), fetch=False, fetch_one=False):
    """Runs SQL in a separate thread to prevent bot lag."""
    def _exec():
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute(query, args)
            if fetch: return cursor.fetchall()
            if fetch_one: return cursor.fetchone()
            conn.commit()
    return await asyncio.to_thread(_exec)

async def load_cache():
    logger.info("⚡ Loading Database into RAM...")
    
    # Load Users
    users = await run_sql("SELECT user_id, lang FROM users", fetch=True)
    for u in users:
        CACHE["users"].add(u[0])
        if u[1]: CACHE["lang"][u[0]] = u[1]
    
    # Load Approved
    approved = await run_sql("SELECT user_id FROM approved", fetch=True)
    CACHE["approved"] = {u[0] for u in approved}
    
    # Load Plans
    plans = await run_sql("SELECT id, name, price, link FROM plans", fetch=True)
    for p in plans:
        CACHE["plans"][p[0]] = {"name": p[1], "price": p[2], "link": p[3]}
        
    # Load Settings
    settings = await run_sql("SELECT key, value FROM settings", fetch=True)
    for k, v in settings:
        CACHE["config"][k] = v
        
    logger.info(f"✅ Loaded {len(CACHE['users'])} users, {len(CACHE['plans'])} plans.")

# ================= INTELLIGENT SENDER (NO ERROR) =================

async def safe_send(bot, chat_id, text=None, photo=None, **kwargs):
    """
    Tries to send a photo. If File ID is wrong, automatically falls back to text.
    If user blocked bot, silently removes them from DB.
    """
    try:
        if photo:
            return await bot.send_photo(chat_id, photo, caption=text, **kwargs)
        elif text:
            return await bot.send_message(chat_id, text, **kwargs)
    except BadRequest as e:
        # Handle "Wrong file identifier" or "File not found"
        if "file" in str(e).lower() or "wrong" in str(e).lower() or "url" in str(e).lower():
            logger.warning(f"⚠️ Invalid Image ID for {chat_id}. Falling back to Text.")
            try:
                # Fallback: Send text only
                return await bot.send_message(chat_id, text, **kwargs)
            except Exception:
                pass
        else:
            logger.error(f"❌ BadRequest for {chat_id}: {e}")
    except Forbidden:
        # User blocked the bot. Remove cleanly.
        if chat_id in CACHE["users"]:
            CACHE["users"].discard(chat_id)
    except Exception as e:
        logger.error(f"❌ Error sending to {chat_id}: {e}")

def get_msg(uid, key, **kwargs):
    lang = CACHE["lang"].get(uid, 'en') 
    text = STRINGS[lang].get(key, STRINGS['en'][key])
    return text.format(**kwargs)

# ================= HANDLERS =================

async def admin_dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    text = (
        "⚡ <b>ADMIN PANEL</b>\n\n"
        "<b>Settings:</b>\n"
        "`/set_upi [id]`\n"
        "`/set_demo_channel_link [link]`\n"
        "`/set_start_text [text]`\n"
        "`/set_start_image` (Reply to image)\n\n"
        "<b>Plans:</b>\n"
        "`/add_plan Name | Price | Link`\n"
        "`/del_plan [id]`\n"
        "`/list_plans`\n\n"
        "<b>Marketing:</b>\n"
        "`/broadcast` (Reply or type text)\n"
        f"👥 <b>Total Users:</b> `{len(CACHE['users'])}`"
    )
    await safe_send(context.bot, update.effective_chat.id, text, parse_mode=ParseMode.HTML)

# --- Settings ---

async def set_demo_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    link = context.args[0] if context.args else None
    if not link: return await safe_send(context.bot, ADMIN_ID, "❌ Usage: `/set_demo_channel_link https://t.me/...`", parse_mode=ParseMode.HTML)
    
    CACHE["config"]["demo_link"] = link
    await run_sql("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", ("demo_link", link))
    await safe_send(context.bot, ADMIN_ID, f"✅ <b>Demo Link Updated:</b>\n{link}", parse_mode=ParseMode.HTML)

async def set_start_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    _, _, new_text = update.message.text.partition(' ')
    if not new_text: return await safe_send(context.bot, ADMIN_ID, "❌ Text cannot be empty.")
    
    CACHE["config"]["start_text"] = new_text
    await run_sql("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", ("start_text", new_text))
    await safe_send(context.bot, ADMIN_ID, "✅ <b>Start text updated!</b>", parse_mode=ParseMode.HTML)

async def set_start_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    file_id = None
    if update.message.reply_to_message and update.message.reply_to_message.photo:
        file_id = update.message.reply_to_message.photo[-1].file_id
    elif update.message.photo:
        file_id = update.message.photo[-1].file_id
    
    if not file_id: return await safe_send(context.bot, ADMIN_ID, "❌ Reply to an image or send one with caption.")
    
    CACHE["config"]["start_img"] = file_id
    await run_sql("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", ("start_img", file_id))
    await safe_send(context.bot, ADMIN_ID, "✅ <b>Start Image Updated!</b>", parse_mode=ParseMode.HTML)

async def set_upi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    if not context.args: return await safe_send(context.bot, ADMIN_ID, "Usage: `/set_upi id`")
    
    upi = context.args[0]
    CACHE["config"]["upi"] = upi
    await run_sql("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", ("upi", upi))
    await safe_send(context.bot, ADMIN_ID, f"✅ <b>UPI set to:</b> `{upi}`", parse_mode=ParseMode.HTML)

# --- Plans ---

async def list_plans(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    if not CACHE["plans"]: return await safe_send(context.bot, ADMIN_ID, "📂 <b>No plans added yet.</b>", parse_mode=ParseMode.HTML)
    
    text = "📋 <b>CURRENT PLANS:</b>\n\n"
    for pid, p in CACHE["plans"].items():
        text += f"🆔 `{pid}`\n📛 {p['name']}\n💰 ₹{p['price']}\n🔗 {p['link']}\n➖➖➖\n"
    await safe_send(context.bot, ADMIN_ID, text, parse_mode=ParseMode.HTML)

async def add_plan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    raw = update.message.text.partition(' ')[2]
    if raw.count('|') != 2: return await safe_send(context.bot, ADMIN_ID, "❌ Format: `/add_plan Name | Price | Link`")
    
    name, price, link = [x.strip() for x in raw.split('|', 2)]
    try: price = int(price)
    except: return await safe_send(context.bot, ADMIN_ID, "❌ Price must be a number.")
    
    pid = f"p{random.randint(1000,9999)}"
    CACHE["plans"][pid] = {"name": name, "price": price, "link": link}
    await run_sql("INSERT INTO plans VALUES (?, ?, ?, ?)", (pid, name, price, link))
    await safe_send(context.bot, ADMIN_ID, f"✅ <b>Plan Added:</b> {name} (₹{price})", parse_mode=ParseMode.HTML)

async def del_plan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    if not context.args: return await safe_send(context.bot, ADMIN_ID, "Usage: `/del_plan id`")
    
    pid = context.args[0]
    if pid in CACHE["plans"]:
        del CACHE["plans"][pid]
        await run_sql("DELETE FROM plans WHERE id=?", (pid,))
        await safe_send(context.bot, ADMIN_ID, "✅ <b>Plan Deleted.</b>", parse_mode=ParseMode.HTML)
    else:
        await safe_send(context.bot, ADMIN_ID, "❌ <b>ID Not Found.</b>", parse_mode=ParseMode.HTML)

# ================= BROADCAST =================

async def broadcast_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    
    msg = update.message.reply_to_message
    text = update.message.text.partition(' ')[2]
    if not msg and not text:
        return await safe_send(context.bot, ADMIN_ID, "❌ <b>Reply to a message</b> or type text to broadcast.", parse_mode=ParseMode.HTML)
    
    users = list(CACHE["users"])
    total = len(users)
    await safe_send(context.bot, ADMIN_ID, f"🚀 <b>Starting Broadcast to {total} users...</b>", parse_mode=ParseMode.HTML)
    
    success = 0
    blocked = 0
    
    # Process in chunks of 50
    for i in range(0, total, 50):
        batch = users[i:i + 50]
        tasks = []
        
        for uid in batch:
            if msg:
                # We use copy_message for exact replication (captions, entities)
                tasks.append(context.bot.copy_message(chat_id=uid, from_chat_id=update.effective_chat.id, message_id=msg.message_id))
            else:
                tasks.append(context.bot.send_message(chat_id=uid, text=text, parse_mode=ParseMode.HTML))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for res, uid in zip(results, batch):
            if isinstance(res, (Forbidden, BadRequest)):
                blocked += 1
                if isinstance(res, Forbidden): CACHE["users"].discard(uid)
            elif isinstance(res, Exception):
                blocked += 1
            else:
                success += 1
        
        await asyncio.sleep(1.0) # Yield control
        
    await safe_send(context.bot, ADMIN_ID, f"✅ <b>Done!</b>\nSuccess: {success}\nBlocked/Failed: {blocked}", parse_mode=ParseMode.HTML)

async def auto_broadcast_loop(context: ContextTypes.DEFAULT_TYPE):
    users = list(CACHE["users"])
    if not users: return
    
    # Shuffle and pick small subset
    random.shuffle(users)
    targets = users[:50]
    
    kb_en = InlineKeyboardMarkup([[InlineKeyboardButton(STRINGS['en']['get_premium'], callback_data='get_premium')]])
    kb_hi = InlineKeyboardMarkup([[InlineKeyboardButton(STRINGS['hi']['get_premium'], callback_data='get_premium')]])
    
    for uid in targets:
        lang = CACHE["lang"].get(uid, 'en')
        msg_text = STRINGS[lang]['broadcast_msg']
        kb = kb_hi if lang == 'hi' else kb_en
        
        # Use safe_send to avoid crashing on blocked users
        await safe_send(context.bot, uid, text=msg_text, reply_markup=kb, parse_mode=ParseMode.HTML)
        await asyncio.sleep(0.1) # Slight delay between sends to be gentle

    # Reschedule
    next_run = random.randint(2400, 9000) # 40 to 150 mins
    context.job_queue.run_once(auto_broadcast_loop, next_run)



user_temp_state = {} 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    uid = user.id
    
    if uid not in CACHE["users"]:
        CACHE["users"].add(uid)
        await run_sql("INSERT OR IGNORE INTO users (user_id) VALUES (?)", (uid,))
    
    if uid not in CACHE["lang"]:
        kb = [[InlineKeyboardButton("🇬🇧 English", callback_data='lang_en'), InlineKeyboardButton("🇮🇳 हिन्दी", callback_data='lang_hi')]]
        await safe_send(context.bot, uid, STRINGS['en']['select_lang'], reply_markup=InlineKeyboardMarkup(kb), parse_mode=ParseMode.HTML)
        return

    await send_main_menu(uid, context)

async def send_main_menu(uid, context):
    demo_link = CACHE["config"]["demo_link"]
    kb = [
        [InlineKeyboardButton(get_msg(uid, 'get_premium'), callback_data='get_premium')],
        [InlineKeyboardButton(get_msg(uid, 'view_demo'), url=demo_link)],
        # Payment proof button removed from here as requested
        [InlineKeyboardButton(get_msg(uid, 'howto'), callback_data='how_to')]
    ]
    # This calls safe_send. If start_img is None or invalid, it sends Text Only.
    await safe_send(context.bot, uid, text=CACHE["config"]["start_text"], photo=CACHE["config"]["start_img"], reply_markup=InlineKeyboardMarkup(kb), parse_mode=ParseMode.HTML)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    uid = query.from_user.id
    data = query.data

    if data.startswith('lang_'):
        CACHE["lang"][uid] = data.split('_')[1]
        await run_sql("UPDATE users SET lang=? WHERE user_id=?", (CACHE["lang"][uid], uid))
        await send_main_menu(uid, context)

    elif data == 'get_premium':
        if not CACHE["plans"]: return await safe_send(context.bot, uid, get_msg(uid, 'plan_expired'), parse_mode=ParseMode.HTML)
        kb = [[InlineKeyboardButton(f"{p['name']} - ₹{p['price']}", callback_data=f'plan_{pid}')] for pid, p in CACHE["plans"].items()]
        await safe_send(context.bot, uid, get_msg(uid, 'choose_plan'), reply_markup=InlineKeyboardMarkup(kb), parse_mode=ParseMode.HTML)

    elif data.startswith('plan_'):
        pid = data.split('_')[1]
        if pid not in CACHE["plans"]: return await safe_send(context.bot, uid, get_msg(uid, 'plan_expired'), parse_mode=ParseMode.HTML)
        p = CACHE["plans"][pid]
        user_temp_state[uid] = {"s": "pay", "pid": pid, "amt": p["price"], "nm": p["name"]}
        
        upi_url = urllib.parse.quote(f"upi://pay?pa={CACHE['config']['upi']}&pn=Service&am={p['price']}&cu=INR")
        qr = f"https://api.qrserver.com/v1/create-qr-code/?size=350x350&data={upi_url}"
        kb = [[InlineKeyboardButton(get_msg(uid, 'pay_btn'), callback_data='paid_verify')]]
        await safe_send(context.bot, uid, text=get_msg(uid, 'pay_caption', name=p['name'], price=p['price']), photo=qr, reply_markup=InlineKeyboardMarkup(kb), parse_mode=ParseMode.HTML)

    elif data == 'paid_verify':
        st = user_temp_state.get(uid)
        if st:
            st["s"] = "wait_ss"
            await safe_send(context.bot, uid, get_msg(uid, 'send_ss', amount=st['amt']), parse_mode=ParseMode.HTML)

    elif data == 'how_to':
        await safe_send(context.bot, uid, get_msg(uid, 'steps'), parse_mode=ParseMode.HTML)



pending_approvals = {}

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    st = user_temp_state.get(user.id)
    if not st or st["s"] != "wait_ss" or not update.message.photo: return

    pending_approvals[user.id] = st["pid"]
    caption = f"🔔 <b>NEW ORDER</b>\n👤 {user.full_name}\n🆔 <code>{user.id}</code>\n🛍️ {st['nm']} - ₹{st['amt']}"
    kb = [[InlineKeyboardButton("✅ APPROVE", callback_data=f'app_{user.id}'), InlineKeyboardButton("❌ REJECT", callback_data=f'rej_{user.id}')]]
    
    await safe_send(context.bot, ADMIN_ID, text=caption, photo=update.message.photo[-1].file_id, reply_markup=InlineKeyboardMarkup(kb), parse_mode=ParseMode.HTML)
    await safe_send(context.bot, user.id, get_msg(user.id, 'verifying'), parse_mode=ParseMode.HTML)
    del user_temp_state[user.id]

async def admin_verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    action, uid = query.data.split('_')
    uid = int(uid)
    
    if action == 'rej':
        await query.edit_message_caption("❌ <b>REJECTED</b>", parse_mode=ParseMode.HTML)
        await safe_send(context.bot, uid, get_msg(uid, 'rejected'), parse_mode=ParseMode.HTML)
    elif action == 'app':
        pid = pending_approvals.get(uid)
        link = CACHE["plans"][pid]["link"] if pid in CACHE["plans"] else "Contact Admin"
        if uid not in CACHE["approved"]:
            CACHE["approved"].add(uid)
            await run_sql("INSERT OR IGNORE INTO approved (user_id) VALUES (?)", (uid,))
        await query.edit_message_caption("✅ <b>APPROVED & LINK SENT</b>", parse_mode=ParseMode.HTML)
        await safe_send(context.bot, uid, get_msg(uid, 'approved', link=link), parse_mode=ParseMode.HTML)

async def auto_accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    req = update.chat_join_request
    uid = req.from_user.id
    if uid in CACHE["approved"]:
        try: await req.approve(); await safe_send(context.bot, uid, get_msg(uid, 'welcome'), parse_mode=ParseMode.HTML);
        except: pass
    else:
        try: await req.decline(); await safe_send(context.bot, uid, get_msg(uid, 'locked'), parse_mode=ParseMode.HTML);
        except: pass

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Silent error handling to keep console clean
    if isinstance(context.error, (Forbidden, BadRequest, TimedOut)):
        return 
    logger.error(msg="Exception while handling an update:", exc_info=context.error)



if __name__ == '__main__':
    # Init DB
    conn = sqlite3.connect(DB_NAME)
    conn.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, lang TEXT DEFAULT NULL)")
    conn.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS plans (id TEXT PRIMARY KEY, name TEXT, price INTEGER, link TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS approved (user_id INTEGER PRIMARY KEY)")
    conn.commit()
    conn.close()

    defaults = Defaults(parse_mode=ParseMode.HTML)
    app = ApplicationBuilder().token(TOKEN).defaults(defaults).build()
    
    
    asyncio.get_event_loop().run_until_complete(load_cache())
    
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_dashboard))
    app.add_handler(CommandHandler("set_upi", set_upi))
    app.add_handler(CommandHandler("set_start_text", set_start_text))
    app.add_handler(CommandHandler("set_start_image", set_start_image))
    app.add_handler(MessageHandler(filters.CaptionRegex(r"^/set_start_image"), set_start_image))
    app.add_handler(CommandHandler("set_demo_channel_link", set_demo_link))
    
    
    app.add_handler(CommandHandler("add_plan", add_plan))
    app.add_handler(CommandHandler("del_plan", del_plan))
    app.add_handler(CommandHandler("list_plans", list_plans))
    app.add_handler(CommandHandler("broadcast", broadcast_handler))
    
    
    app.add_handler(CallbackQueryHandler(admin_verify, pattern="^(app|rej)_"))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(ChatJoinRequestHandler(auto_accept))
    

    app.add_error_handler(error_handler)
    
    if app.job_queue: app.job_queue.run_once(auto_broadcast_loop, 3600)

    print("🚀 bot start 🥹")
    app.run_polling()
