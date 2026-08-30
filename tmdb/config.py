import configparser

# Load environment variables from a .env file
from dotenv import load_dotenv

load_dotenv()


class ConfigManager:
    def __init__(self, filepath: str = "pipeline.cfg"):
        self._config = configparser.ConfigParser()
        files_read = self._config.read(filepath)
        if not files_read:
            raise FileNotFoundError(
                f"Config file '{filepath}' could not be read or does not exist."
            )

    @property
    def base_url(self) -> str:
        return self._config.get("General", "base_url")

    @property
    def language(self) -> str:
        return self._config.get("General", "language")

    @property
    def timeout(self) -> int:
        return self._config.getint("General", "timeout")

    @property
    def max_page(self) -> int:
        return self._config.getint("Pipeline", "max_page")

    def __getattr__(self, name: str):
        # Look across all sections for the matching key
        for section in self._config.sections():
            if self._config.has_option(section, name):
                # Attempt to retrieve as integer first
                try:
                    return self._config.getint(section, name)
                except ValueError:
                    return self._config.get(section, name)

        raise AttributeError(f"'ConfigManager' object has no attribute '{name}'")
