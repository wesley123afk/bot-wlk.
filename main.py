import discord
from discord.ext import commands
import os

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot ligado como {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@bot.command()
async def limpar(ctx, quantidade: int):
    await ctx.channel.purge(limit=quantidade)
    await ctx.send(f"{quantidade} mensagens apagadas", delete_after=3)

@bot.command()
async def ban(ctx, membro: discord.Member):
    await membro.ban()
    await ctx.send(f"{membro} foi banido")

bot.run(os.getenv("TOKEN"))
