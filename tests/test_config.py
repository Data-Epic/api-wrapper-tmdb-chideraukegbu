import pytest

from tmdb.config import ConfigManager


def test_config_manager_reads_properties_correctly(tmp_path):
    cfg_file = tmp_path / "pipeline.cfg"
    cfg_file.write_text(
        "[General]\n"
        "base_url = https://api.themoviedb.org/3\n"
        "language = en-US\n"
        "timeout = 30\n\n"
        "[Pipeline]\n"
        "max_page = 3\n"
    )

    config = ConfigManager(str(cfg_file))

    assert config.base_url == "https://api.themoviedb.org/3"
    assert config.language == "en-US"
    assert config.timeout == 30
    assert config.max_page == 3


def test_config_manager_raises_file_not_found_error(tmp_path):
    missing_file = tmp_path / "non_existent.cfg"

    with pytest.raises(FileNotFoundError, match="could not be read or does not exist"):
        ConfigManager(str(missing_file))


def test_config_manager_getattr_dynamic_lookup(tmp_path):
    cfg_file = tmp_path / "pipeline.cfg"
    cfg_file.write_text(
        "[CustomSection]\nnumeric_setting = 100\nstring_setting = active\n"
    )

    config = ConfigManager(str(cfg_file))

    # Test integer retrieval via __getattr__
    assert config.numeric_setting == 100
    assert isinstance(config.numeric_setting, int)

    # Test string retrieval fallback (when getint raises ValueError)
    assert config.string_setting == "active"
    assert isinstance(config.string_setting, str)
