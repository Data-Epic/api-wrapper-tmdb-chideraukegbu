import requests


class TMDBError(Exception):
    """Custom exception raised for TMDB API failures."""

    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


class TMDBClient:
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://api.themoviedb.org/3",
        language="en-US",
        timeout: int = 5,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = (
            requests.Session()
        )  # For connection pooling, cookies and state management

        # Automatically append authentication and language to every request.
        self.session.params = {
            "api_key": api_key,
            "language": language,
        }

    def request(self, endpoint: str, params: dict | None = None) -> dict:
        """Helper method to construct full endpoint URL and execute GET requests."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()

        except requests.exceptions.Timeout:
            raise TMDBError("Request timed out. Please try again later.")

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code if e.response is not None else None
            if status_code == 401:
                raise TMDBError("Unauthorized: Invalid API key.", status_code)
            elif status_code == 404:
                raise TMDBError("Requested movie or resource not found.", status_code)
            elif status_code == 500:
                raise TMDBError("Internal server error.", status_code)
            elif status_code == 403:
                raise TMDBError("Forbidden: Access denied.", status_code)
            raise TMDBError(f"TMDB request failed: {e!s}", status_code)

        except requests.exceptions.RequestException as e:
            raise TMDBError(f"An error occurred while making the request: {e!s}")

    def get_popular_movies(self, max_pages: int = 5) -> list:
        """Fetches popular movies from TMDB, handling pagination."""
        all_movies = []
        for page in range(1, max_pages + 1):
            response = self.request("/movie/popular", params={"page": page})
            all_movies.extend(response.get("results", []))

            # Stop early if page limit from API response is reached
            total_pages = response.get("total_pages", 1)
            if page >= total_pages:
                break
        return all_movies

    def search_movies(self, query: str, max_pages: int = 5) -> list:
        """Searches for movies based on a query string, handling pagination."""
        all_movies = []
        for page in range(1, max_pages + 1):
            response = self.request(
                "/search/movie", params={"query": query, "page": page}
            )
            all_movies.extend(response.get("results", []))

            total_pages = response.get("total_pages", 1)
            if page >= total_pages:
                break
        return all_movies

    def get_movie_details(self, movie_id) -> dict:
        """Fetches detailed information for a specific movie by its ID."""
        return self.request(f"/movie/{movie_id}")
