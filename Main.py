import time
import discord
from discord.ext import commands

permissao = discord.Intents.default()
permissao.message_content = True
permissao.members = True

Marcio = commands.Bot(intents=permissao, command_prefix="!")

@Marcio.command()
async def Oi(ctx):
    await ctx.send('Oi, tudo bem? Vou te ajudar a não gerar muito lixo em casa! Para eu começar com as dicas, digite "!Evitar_Lixo_Em_Casa", ou se quiser saber os tipos de lixeiras de reciclagem, digite "!Lixeiras"')

@Marcio.command()
async def Tchau(ctx):
    await ctx.send("Tchau! Até a próxima")

@Marcio.command()
async def Evitar_Lixo_Em_Casa(ctx):
    await ctx.send("Claro, vou te ajudar:\n\nO que é reciclado, não é lixo!\nVocê pode separar tudo que é reciclagem e, quando poder, levar para os pontos de coleta.\n\nTente reutilizar tudo o que pode! Por exemplo, você pode guardar sacolas de plástico para utiilizá-las novamente após a primira compra com elas, ao invés de descartá-las toda a vez. \n\nPense duas vezes sempre que for consumir ou comprar algo. compre e consuma somente o necessário, assim evitando desperdícios. \n\nEspero ter ajudado! Você ainda pode fazer mais perguntas e pedir dicas! Seria um prazer.")

@Marcio.command()
async def Lixeiras(ctx):
    await ctx.send("Ah, ok, vou te dizer os tipos de lixeiras de reciclagem então!\n\nPapel: Azul\nPlástico: Vermelho\nVidro: Verde\nMetal: Amarelo\nResíduos orgânicos: Marrom.")

@Marcio.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("Desculpe-me, mas não consegui compreender o que você disse")
        time.sleep(1)
        await ctx.send('Se quiser algumas dicas para evitar gerar lixo em casa, digite "!Evitar_Lixo_Em_Casa". \nTambém, se não souber os tipos de lixeira da reciclagem, digite "!Lixeiras".')
    else:
        raise error

Marcio.run("Coloque um token de bot aqui!")
