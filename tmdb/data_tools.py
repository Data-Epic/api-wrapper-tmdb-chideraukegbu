def get_titles(movies: list[dict]) -> list[str]:
    """Extracts and returns a list of movie titles from the provided movie data."""
    return [movie.get("title", "Unknown Title") for movie in movies]


def filter_by_min_rating(movies: list[dict], min_rating: float) -> list[dict]:
    """Filters the list of movies to include only those with a rating above the specified minimum."""
    return [movie for movie in movies if movie.get("vote_average", 0) >= min_rating]


def top_n_by_popularity(movies: list[dict], n: int) -> list[dict]:
    """Returns the top N movies sorted by popularity."""
    return sorted(movies, key=lambda x: x.get("popularity", 0), reverse=True)[:n]


def average_rating(movies: list[dict]) -> float:
    """Calculates and returns the average rating of the provided list of movies."""
    if not movies:
        return 0.0
    total_rating = sum(movie.get("vote_average", 0) for movie in movies)
    return total_rating / len(movies)


def count_by_release_year(movies: list[dict]) -> dict:
    """Counts the number of movies released each year and returns a dictionary with the year as the key and the count as the value."""
    release_year_count = {}
    for movie in movies:
        release_date = movie.get("release_date", "")
        if release_date:
            year = release_date.split("-")[0]
            if year in release_year_count:
                release_year_count[year] += 1
            else:
                release_year_count[year] = 1
    return release_year_count


def summarise_movie(movie: dict) -> dict:
    """Returns a summary of the movie details."""
    return {
        "title": movie.get("title", "Unknown Title"),
        "release_date": movie.get("release_date", "Unknown Release Date"),
        "rating": movie.get("vote_average", 0),
        "popularity": movie.get("popularity", 0),
        "overview": movie.get("overview", "No overview available."),
    }
