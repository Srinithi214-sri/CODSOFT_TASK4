
import re
import requests
import streamlit as st


TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"
TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"


@st.cache_data(ttl=86400)
def get_movie_poster(movie_title):

    api_key = st.secrets.get("TMDB_API_KEY")

    if not api_key:
        return None

    # Extract the release year from the movie title
    year_match = re.search(r"\((\d{4})\)", movie_title)

    # Remove the year from the search title
    clean_title = re.sub(r"\s*\(\d{4}\)", "", movie_title).strip()

    params = {
        "api_key": api_key,
        "query": clean_title
    }

    if year_match:
        params["primary_release_year"] = year_match.group(1)

    try:
        response = requests.get(
            TMDB_SEARCH_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        results = response.json().get("results", [])

        if not results:
            return None

        poster_path = results[0].get("poster_path")

        if poster_path:
            return TMDB_IMAGE_URL + poster_path

        return None

    except requests.RequestException:
        return None
