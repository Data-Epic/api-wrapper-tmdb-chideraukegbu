import json
import os

from . import data_tools
from .api_client import TMDBClient
from .config import ConfigManager


class Pipeline:
    def __init__(self, config_path: str = "pipeline.cfg"):
        self.config_path = config_path

    def run(self):
        # Load configuration
        _config = ConfigManager(self.config_path)

        api_key = os.getenv("TMDB_API_KEY")
        if not api_key:
            raise ValueError("TMDB_API_KEY environment variable is not set.")

        client = TMDBClient(
            api_key=api_key,
            base_url=_config.base_url,
            language=_config.language,
            timeout=_config.timeout,
        )

        # Force evaluation to list if get_popular_movies returns a generator
        popular_movies = list(client.get_popular_movies(max_pages=_config.max_page))

        report = {
            "titles": data_tools.get_titles(popular_movies),
            "filtered_movies": data_tools.filter_by_min_rating(
                popular_movies, min_rating=7.0
            ),
            "top_5_popular": data_tools.top_n_by_popularity(popular_movies, n=5),
            "average_rating": data_tools.average_rating(popular_movies),
            "count_by_release_year": data_tools.count_by_release_year(popular_movies),
        }

        # Save the report to a JSON file
        with open("movies_report.json", "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=4)
