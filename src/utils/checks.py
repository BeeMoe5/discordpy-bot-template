import discord
from discord import app_commands
from loguru import logger


def is_owner():
    async def predicate(interaction: discord.Interaction):
        logger.info(f"Checking owner for user: {interaction.user.id}")
        if interaction.user.id not in [352216606098587650]:
            logger.info(f"User {interaction.user.id} is not the owner of this bot.")
            raise app_commands.CheckFailure("You are not the owner of this bot.")
        logger.info(f"User {interaction.user.id} is the owner of this bot.")
        return True
    logger.info("Owner check registered.")
    return app_commands.check(predicate)