
import re
import time
import requests
import streamlit as st
from difflib import SequenceMatcher

TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"
TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"


def search_tmdb(params, movie_title):
    for attempt in range(3):
        try:
            response = requests.get(
                TMDB_SEARCH_URL,
                params=params,
                timeout=(5, 20)
            )
            response.raise_for_status()
            return response.json().get("results", [])

        except requests.RequestException as e:
            if attempt == 2:
                print(f"Poster error for {movie_title}: {e}")
                return None

            time.sleep(1.5 * (attempt + 1))

    return None


@st.cache_data(ttl=3600)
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

    results = search_tmdb(params, movie_title)

    if results is None:
        return None

    if not results and year_match:
        params.pop("primary_release_year")
        results = search_tmdb(params, movie_title)

        if results is None:
            return None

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

    return None
