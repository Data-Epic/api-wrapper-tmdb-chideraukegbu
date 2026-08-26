import pytest

from tmdb.config import ConfigManager


def test_config_manager_reads_base_keys_correclty(tmp_path):
    cfg_file = tmp_path / "pipeline.cfg"

    # Include explicit section headers used by ConfigManager
    cfg_file.write_text(
        """[General]
base_url = https://api.themoviedb.org/3
language = en-US
timeout = 30
max_page = 3

[API]
base_url = https://api.themoviedb.org/3
language = en-US
timeout = 30

[Pipeline]
max_page = 3
"""
    )

    config = ConfigManager(str(cfg_file))

    assert config.base_url == "https://api.themoviedb.org/3"
    assert config.language == "en-US"
    assert isinstance(config.max_page, int)
    assert config.max_page == 3
