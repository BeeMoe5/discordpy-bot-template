from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """
    Represents the configuration settings for the bot.

    This class provides configuration for the bot, including its token and command
    prefix. It is designed to read environment variables from a specified `.env` file.
    It also enforces strict type checking and validation of assignments to the
    configuration attributes.
    """

    BOT_TOKEN: str
    BOT_PREFIX: str

    model_config = SettingsConfigDict(
        env_file="../.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        validate_assignment=True,
        extra="forbid",
    )

