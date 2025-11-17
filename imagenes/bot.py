import discord
from discord.ext import commands
import random 
import os
import requests


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command()
async def Hola(ctx):
    await ctx.send ("Hola, ¿que tal estás?")

@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')

#Ejercicio # 3  
@bot.command()
async def randomeme(ctx):
    Memes = os.listdir('Memes')
    img_name = random.choice(Memes)
    with open(f'Memes/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data["url"]

@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    embed = discord.Embed(title="¡Aquí tienes un pato! 🦆")
    embed.set_image(url=image_url)
    await ctx.send(embed=embed)

def animal_image_url():    
    url = 'galeria_imágenes_animales'
    res = requests.get(url)
    data2 = res.json()
    return data2["url2"]

@bot.command('animal')
async def animal(ctx):
    '''Una vez que llamamos al comando animal, el programa llama a la función animal_image_url'''
    Animales = os.listdir('Animales')
    img_name = random.choice(Animales)
    with open(f'Animales/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

bot.run("Tu token")













