import discord
from discord import app_commands
from discord.ext import commands


class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping")
    @app_commands.user_install()
    @app_commands.allowed_contexts(guilds=True)
    async def ping(self, interaction: discord.Interaction):
        return await interaction.response.send_message(
            f"Pong! {round(self.bot.latency * 1000)}ms"
        )

    # @app_commands.command(name="")

async def setup(bot):
    await bot.add_cog(Admin(bot))
