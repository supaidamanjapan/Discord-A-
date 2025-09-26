import discord
from discord.ext import commands
from model import check_picture

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def heh(ctx):
    if ctx.message.attachments:
        for file in ctx.message.attachments:
            await file.save(f"./images/{file.filename}")
            await ctx.send(f"fotoğraf kaydedildi: {file.filename}")
            await ctx.send(check_picture(f"./images/{file.filename}"))
    else:
        await ctx.send("bir fotoğraf ekleyiniz")


bot.run("TOKEN")