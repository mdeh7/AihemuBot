import discord
from discord.ext import commands
from cogs.userExistenceCheck import UserExistenceCheck


intents = discord.Intents.default() # All intents except presences, members & message_content are enabled
intents.message_content = True
intents.messages = True
intents.members = True
intents.moderation = True


class moderatorCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ban(self, ctx, user: discord.User = None, *, reason: str = "No reason provided"):

        try:
            fetchMember = await ctx.guild.fetch_member(user.id)
        except discord.NotFound:
            await ctx.send(f"{user.mention} `{user.id}` is not a member!")
            return

        await fetchMember.send(f"You have been banned from {ctx.guild.name} for: {reason}\n"
                               f"To rejoin, use discord.gg/INVITE_CODE_HERE")
        await ctx.guild.ban(user=fetchMember, reason=reason)
        await ctx.send(f"{fetchMember.mention} `{fetchMember.id}` was banned by {ctx.author.name} for: {reason}!")
        return

    @commands.command()
    async def unban(self, ctx, user: discord.User = None):

        try:
            fetchUserBanEntry = await ctx.guild.fetch_ban(user=user)
        except discord.NotFound:
            await ctx.send(f"{user.mention} `{user.id}` is not banned from this server!")
            return

        await ctx.guild.unban(user=user)
        await ctx.send(f"{user.mention} `{user.id}` was unbanned by {ctx.author.name}!")
        return

    @commands.command()
    async def kick(self, ctx, user: discord.User = None, *, reason: str = "No reason provided"):

        try:
            fetchMember = await ctx.guild.fetch_member(user.id)
        except discord.NotFound:
            await ctx.send(f"{user.mention} `{user.id}` is not a member of this server!")
            return

        await fetchMember.send(f"You have been kicked from {ctx.guild.name} for: {reason}\n"
                               f"To rejoin, use discord.gg/INVITE_CODE_HERE")
        await ctx.guild.kick(user=fetchMember, reason=reason)
        await ctx.send(f"{fetchMember.mention} `{fetchMember.id}` was kicked by {ctx.author.name} for: {reason}!")
        return

    @commands.command() # Forceban bans a user from a server, even if they are not a member
    async def forceban(self, ctx, user: discord.User = None, *, reason: str = "No reason provided"):

        try: # Check to see if a BanEntry exists
            fetchBanEntry = await ctx.guild.fetch_ban(user=user)

        except discord.NotFound: # If no BanEntry exists, the user gets force-banned
            await ctx.guild.ban(user=user, reason=reason)
            await ctx.send(f"{user.mention} `{user.id}` was force-banned by {ctx.author.name} for: {reason}!")
            return

        # If a BanEntry exists, the exception is ignored and this is executed
        await ctx.send(f"{user.mention} `{user.id}` is already banned for: '{fetchBanEntry.reason}'!")
        return

    # Local error handler for forceban command
    """@forceban.error
    async def forceban_error(self, ctx, error):

        if isinstance(error, discord.ext.commands.BadArgument):  # If the user argument is not a valid Discord ID
            await ctx.send("Invalid user ID!")

        else:  # If the user argument is None
            await ctx.send("Missing user ID!")"""

    # Local cog error handler for all moderation commands
    async def cog_command_error(self, ctx, error):
        if isinstance(error, discord.ext.commands.BadArgument):
            await ctx.send(f"Invalid user ID!")
        else:
            await ctx.send(f"Missing user ID!")

async def setup(bot):
    await bot.add_cog(moderatorCommands(bot))