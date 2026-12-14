
import os
import discord
from discord.ext import commands
from discord import app_commands

# =====================================
# CONFIGURATION
# =====================================

TOKEN = os.getenv("DISCORD_BOT_TOKEN", "").strip()

OWNER_ID = 663328038649462784
GUILD_ID = 1553381647607406724

GUILD = discord.Object(id=GUILD_ID)

# =====================================
# TOKEN CHECK
# =====================================

if not TOKEN:
    print("ERROR: DISCORD_BOT_TOKEN was not found!")
    print("Open Wispbyte > Environment.")
    print("Add DISCORD_BOT_TOKEN with your actual bot token.")
    raise SystemExit(1)

# =====================================
# BOT SETUP
# =====================================

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


# =====================================
# EVENTS
# =====================================

@bot.event
async def on_ready():
    print("====================================")
    print(f"Logged in as: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print("====================================")

    try:
        synced = await bot.tree.sync(guild=GUILD)

        print(f"Synced {len(synced)} commands!")
        print(f"Server ID: {GUILD_ID}")
        print("Bot is online!")

    except Exception as error:
        print(f"Command sync error: {error}")


# =====================================
# DM COMMAND
# =====================================

@bot.tree.command(
    name="dm",
    description="Send a DM to a server member",
    guild=GUILD
)
@app_commands.describe(
    user="Select a server member",
    message="Message to send"
)
async def dm(
    interaction: discord.Interaction,
    user: discord.Member,
    message: str
):

    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message(
            "You aren't authorized to use this command.",
            ephemeral=True
        )
        return

    if interaction.guild_id != GUILD_ID:
        await interaction.response.send_message(
            "This command can only be used in the configured server.",
            ephemeral=True
        )
        return

    await interaction.response.defer(ephemeral=True)

    try:
        await user.send(message)

        await interaction.followup.send(
            f"Successfully sent a DM to {user.mention}.",
            ephemeral=True
        )

        print(f"DM sent to {user} ({user.id})")

    except discord.Forbidden:
        await interaction.followup.send(
            "Couldn't DM this user. Their privacy settings may prevent it.",
            ephemeral=True
        )

    except discord.NotFound:
        await interaction.followup.send(
            "User not found.",
            ephemeral=True
        )

    except discord.HTTPException as error:
        await interaction.followup.send(
            f"Discord API error: {error}",
            ephemeral=True
        )


# =====================================
# START BOT
# =====================================

if __name__ == "__main__":
    try:
        bot.run(TOKEN)
    except discord.LoginFailure:
        print("ERROR: Invalid Discord bot token!")
    except Exception as error:
        print(f"BOT ERROR: {error}")
