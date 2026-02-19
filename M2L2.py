import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
############ Your Code ###################################
@bot.command()
async def gogreen(ctx):
    with open('images/greeny1.jpg', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)


############ Your Code ###################################
bot.run("MTQ2ODc2NDcwNzQ2MzYzMTA2Mg.GtZlea.eh2Y9RKxdMHxRMEqjLUkik1pl3yJQnhlO69uOc")