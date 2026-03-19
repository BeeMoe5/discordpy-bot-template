import discord
from discord import app_commands
from discord.ext import commands
from bot import Bot
from loguru import logger
from utils import checks


class Admin(commands.Cog):
    def __init__(self, bot: Bot):
        self.bot = bot

    @app_commands.command(name="ping")
    @app_commands.user_install()
    @app_commands.allowed_contexts(guilds=True)
    async def ping(self, interaction: discord.Interaction):
        return await interaction.response.send_message(
            f"Pong! {round(self.bot.latency * 1000)}ms"
        )

    @app_commands.command(name="synctree")
    @checks.is_owner()
    async def synctree(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        await self.bot.tree.sync()
        await interaction.followup.send("Sync complete!", ephemeral=True)

    @app_commands.command(name="reload")
    @checks.is_owner()
    async def reload(self, interaction: discord.Interaction, extension: str = "all"):
        await interaction.response.defer(ephemeral=True)
        if extension == "all":
            logger.info("Reloading all cogs")
            for cog in self.bot.cogs.values():
                logger.info(f"Reloading cog {cog.qualified_name}")
                await self.bot.reload_extension(cog.qualified_name)
                logger.info(f"Cog {cog.qualified_name} reloaded")
            logger.info("All cogs reloaded!")
        else:
            logger.info(f"Reloading cog {extension}")
            await self.bot.reload_extension(extension)
            logger.info(f"Cog {extension} reloaded")
        await interaction.followup.send("Cogs reloaded!", ephemeral=True)
        logger.info("Cogs reloaded!")

    @app_commands.command(name="test")
    @checks.is_owner()
    async def test(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        reply = interaction.ta
        await interaction.followup.send("Test!", ephemeral=True)


async def setup(bot):
    await bot.add_cog(Admin(bot))
