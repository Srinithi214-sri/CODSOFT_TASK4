
import re
import requests
import streamlit as st
from difflib import SequenceMatcher

TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"
TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"


@st.cache_data(ttl=86400)
def get_movie_poster(movie_title):

    try:
        api_key = st.secrets["TMDB_API_KEY"]
    except Exception:
        return None

    year_match = re.search(r"\((\d{4})\)", movie_title)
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

        # Retry without year if no results
        if not results and year_match:
            params.pop("primary_release_year")
            response = requests.get(
                TMDB_SEARCH_URL,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            results = response.json().get("results", [])

        # Find the closest matching title with a poster
        best_match = None
        best_score = 0

        for movie in results:
            title = movie.get("title", "")
            poster = movie.get("poster_path")

            if not poster:
                continue

            score = SequenceMatcher(
                None,
                clean_title.lower(),
                title.lower()
            ).ratio()

            if score > best_score:
                best_score = score
                best_match = poster

        if best_match and best_score >= 0.65:
            return TMDB_IMAGE_URL + best_match

    except requests.RequestException:
        return None

    return None
