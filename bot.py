
import os
import random
from pathlib import Path

import discord
from dotenv import load_dotenv

# =====================================
# ENVIRONMENT
# =====================================

env_paths = [
    Path.cwd() / ".env",
    Path("/home/container/.env"),
    Path("/.env"),
]

for env_path in env_paths:
    if env_path.is_file():
        load_dotenv(env_path)
        print(f"Loaded environment file: {env_path}")

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

if not TOKEN:
    raise RuntimeError(
        "DISCORD_BOT_TOKEN is missing. Check the Wispbyte environment file."
    )

# =====================================
# CONFIGURATION
# =====================================

TARGET_USER_ID = 1215940150866219019
TARGET_CHANNEL_ID = 1553381648425287792

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

# =====================================
# GOAT LARP MESSAGES
# =====================================

LARPS = [
    "TWIN IM THE GOAT JUST LIKE YOU",
    "IM THE W DEV JUST LIKE YOU",
    "TWIN I AM HIM",
    "IM LITERALLY THE GOAT",
    "I AM THE BEST DEV ALIVE",
    "TWIN WE ARE BOTH THE GOAT",
    "IM YOU BUT JUST AS MUCH OF A GOAT",
    "I AM THE DEFINITION OF A W",
    "TWIN I AM THE W DEV",
    "IM THE GOAT OF ALL GOATS",
    "I AM HIM JUST LIKE YOU",
    "TWIN NOBODY IS MORE GOATED THAN ME",
    "IM THE MOST GOATED DEV",
    "I AM SIMPLY THE GOAT",
    "TWIN I WAS BORN TO BE HIM",
    "IM THE BIGGEST W IN HISTORY",
    "I AM THE REAL GOAT",
    "TWIN I AM JUST LIKE YOU",
    "IM THE DEV OF THE CENTURY",
    "I AM THE ULTIMATE W DEV",
    "TWIN WE SHARE THE SAME GOAT STATUS",
    "IM HIM AND I KNOW IT",
    "I AM THE MOST GOATED PERSON ALIVE",
    "TWIN I AM THE DEFINITION OF PEAK",
    "IM THE GOAT AND THATS A FACT",
    "I AM THE W DEV EVERYONE NEEDS",
    "TWIN I AM LITERALLY HIM",
    "IM THE MOST ICONIC DEV EVER",
    "I AM THE GOAT JUST LIKE YOU TWIN",
    "TWIN MY GOAT STATUS IS UNMATCHED",
    "IM THE GREATEST TO EVER DO IT",
    "I AM THE KING OF BEING HIM",
    "TWIN I AM PEAK JUST LIKE YOU",
    "IM THE W DEV OF ALL TIME",
    "I AM UNDENIABLY THE GOAT",
    "TWIN WE ARE THE TWO GREATEST",
    "IM THE GOAT, IM HIM, IM THE W DEV",
    "I AM THE PINNACLE OF GOATNESS",
    "TWIN I AM BUILT TO BE THE GOAT",
    "IM JUST LIKE YOU BECAUSE IM HIM",
    "I AM THE MOST W PERSON EVER",
    "TWIN I AM THE GOAT AND YOU KNOW IT",
    "IM THE GOAT IN EVERY UNIVERSE",
    "I AM THE LEGEND HIMSELF",
    "TWIN I AM THE W DEV JUST LIKE YOU",
    "IM HIM FOREVER",
    "I AM THE FINAL FORM OF A GOAT",
    "TWIN NOBODY CAN MATCH MY GOATNESS",
    "IM THE GREATEST DEV TO EVER EXIST",
    "I AM THE GOAT. SIMPLE AS THAT."
]

# =====================================
# EVENTS
# =====================================

@client.event
async def on_ready():
    print("=" * 40)
    print(f"Logged in as: {client.user}")
    print(f"Targeting user: {TARGET_USER_ID}")
    print(f"Allowed channel: {TARGET_CHANNEL_ID}")
    print("GOAT LARP MODE ACTIVATED")
    print("Replies delete after 5 seconds")
    print("=" * 40)


@client.event
async def on_message(message):

    if message.author.bot:
        return

    if message.author.id != TARGET_USER_ID:
        return

    if message.channel.id != TARGET_CHANNEL_ID:
        return

    reply = random.choice(LARPS)

    try:
        bot_message = await message.reply(
            reply,
            mention_author=False
        )

        print(f"[GOAT LARP] {reply}")

        await bot_message.delete(delay=5)

    except discord.HTTPException as error:
        print(f"[ERROR] {error}")


# =====================================
# START
# =====================================

client.run(TOKEN)
