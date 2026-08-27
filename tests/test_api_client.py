from unittest.mock import MagicMock, patch

import pytest
import requests

from tmdb.api_client import TMDBClient, TMDBError


@patch("requests.Session.get")
def test_pagination_with_fake_responses(mock_get):
    mock_response_1 = MagicMock()
    mock_response_1.json.return_value = {
        "page": 1,
        "total_pages": 2,
        "results": ["movie_a", "movie_b"],
    }
    mock_response_1.raise_for_status.return_value = None

    mock_response_2 = MagicMock()
    mock_response_2.json.return_value = {
        "page": 2,
        "total_pages": 2,
        "results": ["movie_c"],
    }
    mock_response_2.raise_for_status.return_value = None

    mock_get.side_effect = [mock_response_1, mock_response_2]

    client = TMDBClient(
        api_key="fake_api_key",
        base_url="https://api.themoviedb.org/3",
        language="en-US",
        timeout=5,
    )

    results = list(client.get_popular_movies(max_pages=2))

    assert mock_get.call_count == 2
    assert len(results) == 3
    assert results == ["movie_a", "movie_b", "movie_c"]


@patch("requests.Session.get")
def test_max_pages_cap_stops_requests(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "page": 1,
        "total_pages": 5,
        "results": ["movie_a", "movie_b"],
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    client = TMDBClient(
        api_key="fake_api_key",
        base_url="https://api.themoviedb.org/3",
        language="en-US",
        timeout=5,
    )

    results = list(client.get_popular_movies(max_pages=1))

    assert mock_get.call_count == 1
    assert len(results) == 2


@patch("requests.Session.get")
def test_error_handling_raises_custom_exception(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout

    client = TMDBClient(
        api_key="fake_api_key",
        base_url="https://api.themoviedb.org/3",
        language="en-US",
        timeout=5,
    )

    with pytest.raises(TMDBError):
        list(client.get_popular_movies(max_pages=1))


@pytest.mark.parametrize(
    "status_code, expected_message",
    [
        (401, "Unauthorized: Invalid API key."),
        (404, "Requested movie or resource not found."),
        (403, "Forbidden: Access denied."),
        (500, "Internal server error."),
    ],
)
@patch("requests.Session.get")
def test_http_errors_raise_custom_tmdb_error(mock_get, status_code, expected_message):
    mock_response = MagicMock()
    mock_response.status_code = status_code
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        response=mock_response
    )
    mock_get.return_value = mock_response

    client = TMDBClient(api_key="fake_api_key")

    with pytest.raises(TMDBError, match=expected_message) as exp_info:
        client.get_movie_details(100)

    assert exp_info.value.status_code == status_code
