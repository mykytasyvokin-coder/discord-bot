import discord
from dotenv import load_dotenv
load_dotenv()
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Бот запущен как {bot.user}")

@bot.command()
async def add(ctx, value: int):
    await ctx.send(f"Ты добавил {value}")

import os
bot.run(os.getenv("BOT_TOKEN"))

