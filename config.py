# Fill your values between the quotes, or set environment variables (they win).
# Never push real tokens to a public repo.
import os
from dotenv import load_dotenv

load_dotenv()


def env(name, value=""):
    return os.environ.get(name) or value


# Required
API_ID = int(env("API_ID", "31928554") or 0)      # my.telegram.org
API_HASH = env("API_HASH", "f335cd33b87719e41de3a0125a08852f")            # my.telegram.org
BOT_TOKEN = env("BOT_TOKEN", "9123026171:AAHc7_PjQ6_xdZHCZJEergE779p2swzBA94")          # @BotFather
DB_URI = env("DB_URI", "mongodb+srv://paramjeet2625_db_user:Param49@cluster0.aldzqtv.mongodb.net/")                # MongoDB connection string

# Optional
ADMINS = int(env("ADMINS", "1430108339") or 0)      # your Telegram ID, for /broadcast
START_PIC = env("START_PIC", "")          # image URL shown on /start
WAITING_TIME = int(env("WAITING_TIME", "3"))  # seconds between posts (higher is safer)
MAX_BATCH = int(env("MAX_BATCH", "1000"))     # most posts in one batch
SESSION_STRING = env("SESSION_STRING", "")

_missing = [n for n in ("API_ID", "API_HASH", "BOT_TOKEN", "DB_URI") if not globals()[n]]
if _missing:
    raise SystemExit(f"Fill these in config.py or the environment: {', '.join(_missing)}")
