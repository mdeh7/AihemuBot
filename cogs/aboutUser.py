from discord.ext import commands
from discord import Embed
import discord
import datetime
import json

class aboutUser(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def about(self, ctx, user: discord.User):

        fetchedUser = await self.bot.fetch_user(user.id)
        numberOfUserFlags = len(fetchedUser.public_flags.all())

        with open("cogs/registry/DiscordPublicUserFlags.json", "r") as flags_obj:
            userFlagsJson = json.load(flags_obj)

        # print(userFlagsJson)

        userFlagsArray = []
        userBadges = []

        # This for loop is for adding the flag IDs to the userFlagsArray
        for i in range(0, numberOfUserFlags):
            userFlagsArray.append(fetchedUser.public_flags.all()[i][1])
        # print(f'The userFlagsArray array contains {userFlagsArray}')

        # This for loop is for adding the name of the flag IDs (i.e. the badge names)
        for i in range(0, numberOfUserFlags):
            if str(userFlagsArray[i]) in userFlagsJson:
                userBadges.append(userFlagsJson[str(userFlagsArray[i])].get('name'))
        # print(f'The userBadges array contains {userBadges}')

        userFlagsEmbedString = ', '.join(userBadges)

        if userFlagsEmbedString: # If the string is empty (i.e. no badges have been found)
            pass
        else:
            userFlagsEmbedString = 'No badges found!'

        # print(f'userFlagsEmbedString is {userFlagsEmbedString}')

        if user.accent_colour is None:
            userAccentColour = 0x5865F2
        else:
            userAccentColour = user.accent_colour

        # Creating and populating the embed
        userEmbed = Embed(title=f'{user} - {user.id}', color=userAccentColour, description=f"Badges: {userFlagsEmbedString}", url=f'https://discord.com/users/{user.id}')
        userEmbed.add_field(name='Account Creation Date:', value=fetchedUser.created_at.strftime('%Y-%m-%d %H:%M:%S'))
        userEmbed.add_field(name='Bot Account:', value='Yes' if fetchedUser.bot else 'No')
        userEmbed.add_field(name='Discord Staff:', value='Yes' if fetchedUser.public_flags.staff else 'No')
        userEmbed.set_thumbnail(url=user.avatar)
        userEmbed.set_footer(icon_url=ctx.author.avatar, text=f'Requested by {ctx.author} @ {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}')

        await ctx.send(embed=userEmbed)



    # Local cog error handler
    @commands.command()
    async def joindate(self, ctx, user: discord.User = None):

        if user is None:
            await ctx.send(f'You joined at {ctx.author.joined_at.strftime("%Y-%m-%d %H:%M:%S")}')
            return

        try:
            fetchMember = await ctx.guild.fetch_member(user.id)
        except discord.NotFound:
            await ctx.send(f"{user.mention} `{user.id}` is not a member!")
            return
        await ctx.send(f'{fetchMember.name} joined at {fetchMember.joined_at.strftime("%Y-%m-%d %H:%M:%S")}')
        return



    # Local cog error handler
    async def cog_command_error(self, ctx, error):
        if isinstance(error, discord.ext.commands.BadArgument):
            await ctx.send(f"Invalid user ID!")
        else:
            await ctx.send(f"Missing user ID!")


async def setup(bot):
    await bot.add_cog(aboutUser(bot))