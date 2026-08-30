import json
from unittest.mock import patch

import pytest

from tmdb.pipeline import Pipeline


def test_pipeline_run_creates_report(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("TMDB_API_KEY", "fake_api_key")

    # Create temporary pipeline.cfg with both [Pipeline] and [General] sections
    cfg_file = tmp_path / "pipeline.cfg"
    cfg_file.write_text(
        "[Pipeline]\n"
        "max_page = 1\n\n"
        "[General]\n"
        "base_url = https://api.themoviedb.org/3\n"
        "language = en-US\n"
        "timeout = 5\n"
    )

    mock_movies = [
        {
            "id": 1,
            "title": "Inception",
            "vote_average": 8.8,
            "popularity": 120.5,
            "release_date": "2010-07-16",
        },
        {
            "id": 2,
            "title": "Interstellar",
            "vote_average": 8.6,
            "popularity": 95.0,
            "release_date": "2014-11-07",
        },
    ]

    with patch(
        "tmdb.pipeline.TMDBClient.get_popular_movies", return_value=mock_movies
    ) as mock_fetch:
        pipeline = Pipeline(config_path=str(cfg_file))
        pipeline.run()

        mock_fetch.assert_called_once_with(max_pages=1)

    report_file = tmp_path / "movies_report.json"
    assert report_file.exists(), "movies_report.json was not created"

    report_data = json.loads(report_file.read_text(encoding="utf-8"))
    expected_keys = {
        "titles",
        "filtered_movies",
        "top_5_popular",
        "average_rating",
        "count_by_release_year",
    }

    assert expected_keys.issubset(report_data.keys())
    assert report_data["titles"] == ["Inception", "Interstellar"]
