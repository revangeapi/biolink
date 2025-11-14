import os
import builtins
import logging
from pyrogram import Client
from dotenv import load_dotenv
from RADHE.modules import load_all_modules

# ============================
# Load Environment
# ============================
load_dotenv()

# ============================
# Logging Setup
# ============================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
log = logging.getLogger("RadheGuardian")

# ============================
# Initialize Bot
# ============================
API_ID = int(os.getenv("API_ID","35018402"))
API_HASH = os.getenv("API_HASH","ce6063abcb7deaf774c4fe5b98800877")
BOT_TOKEN = os.getenv("BOT_TOKEN","8542458244:AAEXG1syzqECBWMWWcn5w0q7fKE3f9alC48")

app = Client(
    "radhe_guardian",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)
builtins.app = app

# ============================
# Load All Modules
# ============================
try:
    load_all_modules()
    log.info("✅ All RADHE modules loaded successfully.")
except Exception as e:
    log.error(f"❌ Failed to load modules: {e}")

# ============================
# Run Bot
# ============================
if __name__ == "__main__":
    log.info("🚀 Starting Radhe Guardian Bot...")
    app.run()
