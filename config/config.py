import json
from pathlib import Path


class Config:

    _config = None

    @classmethod
    def load(cls):

        if cls._config is None:

            config_path = (
                Path(__file__).parent / "settings.json"
            )

            with open(config_path, "r", encoding="utf-8") as file:
                cls._config = json.load(file)

        return cls._config


settings = Config.load()

APPLICATION = settings["application"]
CREDENTIALS = settings["credentials"]
TEST_DATA = settings["test_data"]