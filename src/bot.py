import discord
from discord.ext import commands
import os
from loguru import logger


class Bot(commands.Bot):
    def __init__(self, command_prefix: str, help_command: commands.HelpCommand = commands.MinimalHelpCommand(), *args, **kwargs):
        command_prefix = self.command_prefix = commands.when_mentioned_or(command_prefix)
        super().__init__(command_prefix=command_prefix, help_command=help_command, *args, **kwargs)
        self.run_once: bool = False

    async def on_ready(self):
        logger.success(f'Logged in as {self.user} (ID: {self.user.id})')
        if not self.run_once:
            await self.load_cogs()
            # await self.tree.sync()
            self.run_once = True

    # async def on_interaction(self, interaction: discord.Interaction):
    #     print(f"Interaction received: {interaction}")

    async def load_cogs(self):
        for filename in os.listdir('./cogs'):
            if filename.endswith('.py'):
                try:
                    await self.load_extension(f'cogs.{filename[:-3]}')
                    logger.success(f'Loaded cog {filename}')
                except Exception as e:
                    logger.error(f'Failed to load cog {filename}: {e}')
