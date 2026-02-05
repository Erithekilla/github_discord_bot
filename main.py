import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands
import os

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
intents = nextcord.Intents.all()
intents.message_content = True
bot = commands.Bot("d!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logado com {bot.user}!")

    for filename in os.listdir('./cogs/'):
        if filename.endswith('.py'):
            try:
                bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"{filename} carregada.")
            except Exception as e:
                print(f"Erro ao carregar {filename}: {e}")

    myAct = nextcord.Activity(type=nextcord.ActivityType.custom, name="test", state="Em construção...")
    await bot.change_presence(status=nextcord.Status.idle, activity=myAct)
    await bot.sync_all_application_commands()
    print(f"Bot iniciado.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content == bot.user.mention:
        await message.channel.send(f"Oi, eu sou o Erickroyal0101!")

    await bot.process_commands(message)

if __name__ == '__main__':
    bot.run(token=TOKEN)

