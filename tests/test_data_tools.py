import pytest

from tmdb.data_tools import (
    average_rating,
    count_by_release_year,
    filter_by_min_rating,
    top_n_by_popularity,
)


@pytest.fixture
def movies():
    return [
        {
            "title": "Movie A",
            "vote_average": 8.5,
            "release_date": "2020-01-01",
            "popularity": 100,
        },
        {
            "title": "Movie B",
            "vote_average": 6.0,
            "release_date": "2021-05-15",
            "popularity": 150,
        },
        {
            "title": "Movie C",
            "vote_average": 7.5,
            "release_date": "2020-07-20",
            "popularity": 200,
        },
        {
            "title": "Movie D",
            "vote_average": 9.0,
            "release_date": "2019-03-10",
            "popularity": 50,
        },
    ]


def test_filter_by_min_rating(movies):
    filtered = filter_by_min_rating(movies, min_rating=7.0)
    assert len(filtered) == 3


def test_top_n_by_popularity(movies):
    top_movies = top_n_by_popularity(movies, n=2)
    assert len(top_movies) == 2
    assert top_movies[0]["title"] == "Movie C"
    assert top_movies[1]["title"] == "Movie B"


def test_average_rating(movies):
    avg_rating = average_rating(movies)
    assert avg_rating == pytest.approx((8.5 + 6.0 + 7.5 + 9.0) / 4)


def test_count_by_release_year(movies):
    count = count_by_release_year(movies)
    assert type(count) == dict
    assert count == {"2020": 2, "2021": 1, "2019": 1}
