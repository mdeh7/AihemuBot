import datetime
import discord
from discord.ext import commands
from discord.ext.commands import BadUnionArgument, UserConverter, UserNotFound, MemberConverter, MemberNotFound
from typing import Union
import asyncio

intents = discord.Intents.default() # All intents except presences are enabled
intents.message_content = True
intents.messages = True
intents.members = True


with open("cogs/registry/bot_prefix.txt", "r") as bot_prefix_obj:
    aihemuBotPrefix = bot_prefix_obj.readline()

# bot = commands.Bot(command_prefix=aihemuBotPrefix, intents=intents, case_insensitive=True)

class Aihemu(commands.Bot):

    def __init__(self):
        super().__init__(command_prefix=aihemuBotPrefix, intents=intents, case_insensitive=True)


    async def on_ready(self):
        print(f'Login as {self.user} successful!')
        await self.load_extension("cogs.aboutUser")
        await self.load_extension("cogs.moderation")
        await self.load_extension("cogs.botconfig")



AihemuBot = Aihemu()
# AihemuBot.run("Bot_Token_Here")

# @AihemuBot.command() is a decorator that registers the commands below to the bot
# Aihemu class must be instantiated before you can use the decorator
@AihemuBot.command()
async def membercount(ctx):
    await ctx.send(f"Member count: {ctx.guild.member_count}") # Displays the total number of users, including other bots


"""@bot.event
async def on_ready():
    print(f'Login as {bot.user} successful!')

@bot.event
async def on_connect():
    print(f"{bot.user} has successfully connected to Discord!")

@bot.event
async def on_disconnect():
    print(f"{bot.user} has disconnected from Discord!")
"""

# AihemuBot = Aihemu()
AihemuBot.run("Bot_Token_Here")