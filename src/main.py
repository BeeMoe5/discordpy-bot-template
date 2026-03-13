from bot import Bot
from config import Config
from utils import setup_logging
from loguru import logger
import uvloop
import discord


config = Config()
intents = discord.Intents().default()
bot = Bot(command_prefix=config.BOT_PREFIX, intents=intents)


@logger.catch
async def main():
    setup_logging()
    async with bot:
        await bot.start(config.BOT_TOKEN)
        logger.success("Bot is running!")


if __name__ == "__main__":
    logger.info("Starting bot application..")
    uvloop.run(main())
