
import os
import random
import discord

# =====================================
# CONFIGURATION
# =====================================

TOKEN = os.getenv("DISCORD_TOKEN")
TARGET_USER_ID = 1532499778108264549

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN environment variable is missing!")

# =====================================
# DISCORD CLIENT
# =====================================

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

# =====================================
# GOAT LARP MESSAGES
# =====================================

LARPS = [
    "TWIN IM THE GOAT JUST LIKE YOU",
    "IM LITERALLY HIM",
    "TWIN WE ARE BOTH GOATED",
    "IM THE GOAT OF ALL GOATS",
    "NOBODY IS MORE GOATED THAN US",
    "TWIN I HAVE REACHED YOUR LEVEL",
    "IM HIM JUST LIKE YOU",
    "WE ARE THE DEFINITION OF PEAK",
    "TWIN MY GOAT STATUS IS UNMATCHED",
    "IM THE BIGGEST W IN HISTORY",
    "YOU ARE THE GOAT AND SO AM I",
    "TWIN WE ARE DIFFERENT BREEDS",
    "IM BUILT DIFFERENT JUST LIKE YOU",
    "THE GOAT RECOGNIZES THE GOAT",
    "TWIN I WAS BORN TO BE HIM",
    "IM THE FINAL BOSS OF GOATNESS",
    "WE ARE THE TWO GREATEST",
    "TWIN I AM SIMPLY HIM",
    "IM UNDENIABLY THE GOAT",
    "YOU INSPIRED MY GOATNESS",
    "TWIN WE ARE PEAK HUMAN PERFORMANCE",
    "IM THE GOAT IN EVERY UNIVERSE",
    "NOBODY CAN MATCH OUR GOATNESS",
    "TWIN I AM ON YOUR LEVEL",
    "THE WORLD IS NOT READY FOR US",
    "IM HIM FOREVER",
    "TWIN WE ARE THE GOAT DUO",
    "I HAVE ASCENDED TO GOAT STATUS",
    "IM THE DEFINITION OF A W",
    "TWIN ABSOLUTE GOAT BEHAVIOUR",
    "PHANTOM2FX IS THE GOAT",
    "TWIN YOU ARE ACTUALLY HIM",
    "GOAT RECOGNIZES GOAT",
    "WE ARE ABOVE THE COMPETITION",
    "TWIN THIS IS WHAT PEAK LOOKS LIKE",
    "IM JUST LIKE PHANTOM2FX",
    "THE GOAT ENERGY IS UNMATCHED",
    "TWIN WE CANNOT BE STOPPED",
    "IM THE SECOND COMING OF THE GOAT",
    "PHANTOM2FX YOU ARE BUILT DIFFERENT",
    "TWIN WE ARE LEGENDARY",
    "I AM HIM AND YOU ARE HIM",
    "PURE GOAT BEHAVIOUR",
    "TWIN WE ARE THE STANDARD",
    "NOBODY DOES IT LIKE US",
    "IM THE GOAT JUST ACCEPT IT",
    "PHANTOM2FX IS THE DEFINITION OF PEAK",
    "TWIN WE ARE SIMPLY UNMATCHED",
    "GOAT STATUS CONFIRMED",
    "WE ARE THE REASON GOAT IS A WORD"
]

# =====================================
# EVENTS
# =====================================

@client.event
async def on_ready():
    print("=" * 40)
    print(f"Logged in as: {client.user}")
    print(f"Targeting Phantom2fx: {TARGET_USER_ID}")
    print("GOAT LARP MODE ACTIVATED")
    print("Messages delete after 5 seconds")
    print("=" * 40)


@client.event
async def on_message(message):

    if message.author.bot:
        return

    if message.author.id != TARGET_USER_ID:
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
