import sys
from pathlib import Path
from loguru import logger


def _file_filter(record) -> bool:
    level = record["level"].no
    return level <= 10 or level >= 40  #


def setup_logging():
    Path("../logs").mkdir(exist_ok=True)

    logger.remove()

    logger.add(
        sys.stderr,
        level="DEBUG",
        colorize=True,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - {message}"
    )

    logger.add(
        "../logs/{time:YYYY-MM-DD}.log",
        level="DEBUG",
        filter=_file_filter,
        rotation="00:00",
        retention="7 days",
        compression="zip",
        enqueue=True,
        backtrace=True,
        diagnose=True,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"
    )
    logger.success("Logger setup complete")
