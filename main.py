import discord
from discord.ext import commands
import random
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

ideas = {
    "plastico": [
        "Haz una maceta con botellas ",
        "Crea un organizador con envases "
    ],
    "papel": [
        "Haz libretas recicladas ",
        "Crea decoración con papel "
    ],
    "vidrio": [
        "Convierte frascos en lámparas ",
        "Haz vasos decorativos "
    ]
}

@bot.event
async def on_ready():
    print(f"Estamos dentro! {bot.user}")

@bot.command()
async def test(ctx, *args):
    respuesta = " ".join(args)
    await ctx.send(respuesta)

@bot.command()
async def reciclaje(ctx, *, pregunta):
    pregunta = pregunta.lower()

    if any(p in pregunta for p in ["botella", "plastico", "envase"]):
        categoria = "plastico"
    elif any(p in pregunta for p in ["papel", "carton"]):
        categoria = "papel"
    elif any(p in pregunta for p in ["vidrios", "frasco"]):
        categoria = "vidrio"
    else:
        await ctx.send(" No entendí el material")
        return

    idea = random.choice(ideas[categoria])
    await ctx.send(f" Idea: {idea}")

bot.run("")

