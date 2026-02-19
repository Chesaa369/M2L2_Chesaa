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
    await ctx.send(f'Heyyo folks! Lets make crafts from recycled materials ^^')
    await ctx.send(f'Choose you theme:')
    await ctx.send(f'Aesthethic crafts 🌸 (use $gethic) or Robotic crafts 🤖 (use $gbot)')
#GETHIC
@bot.command()
async def gethic(ctx):
    with open('images/gethic.png', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)
    await ctx.send(f'Mirror Cake -> https://youtube.com/shorts/GEC8pcsBh9k?si=ux7snwsnwX49d0mV')
    await ctx.send(f'Chess Board -> https://id.pinterest.com/pin/4081455907614134/')
    await ctx.send(f'Plastic Spoon Flower -> https://youtu.be/14RDv4apYUE?si=q8XQT2kYKiefrC1c')

#GBOT
@bot.command()
async def gbot(ctx):
    with open('images/gbot.png', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)
    await ctx.send(f'Infinite Loop Waterwheel -> https://youtube.com/shorts/_kn7YHPI4uA?si=-in-oT0kz-oS9R2U')
    await ctx.send(f'Cardbox Bin -> https://id.pinterest.com/pin/1106618939704615317/')
    await ctx.send(f'Coin Bank -> https://youtu.be/Y6Be22k8jBQ?si=sgtsl66rZmklnjPP')



############ Your Code ###################################
bot.run("MTQ2ODc2NDcwNzQ2MzYzMTA2Mg.GiOctC.bcIoof76mwVDSzin-6WOw8o2wSQVfPAyD9MSlk")