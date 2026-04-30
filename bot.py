import sys, types
from flask import Flask
from threading import Thread

# Fix audioop
m = types.ModuleType("audioop")
m.error = Exception
for func in ["getsample", "max", "minmax", "avg", "rms", "findfit", "findfactor", "findmax"]:
    setattr(m, func, lambda *args, **kwargs: None)
sys.modules["audioop"] = m

import discord
from discord.ext import commands

app = Flask('')
@app.route('/')
def home():
    return "Bot is online!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

intents = discord.Intents.default()
intents.message_content = True 
bot = commands.Bot(command_prefix='.', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ Bot {bot.user.name} online!')

@bot.command()
async def ping(ctx):
    await ctx.send(f'🏓 Pong! Latency: {round(bot.latency * 1000)}ms')

TOKEN = 'MTQ5OTQ1MDIyMjcxODQ4ODgyNg.GA4bDa._mo4CYL08x3bYsKad4s4BETyFjieSgJjl67HNY'

if __name__ == "__main__":
    keep_alive()
    bot.run(TOKEN)
