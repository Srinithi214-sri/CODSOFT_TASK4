import os
import re
import html
import base64
import mimetypes
from concurrent.futures import ThreadPoolExecutor

import requests
import streamlit as st
from poster_service import get_movie_poster
from recommender import movies, recommend_movie

# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="MovieFlix | Discover Movies",
    page_icon="🎬",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# --------------------------------
# Helpers: background image
# --------------------------------

def get_background_css():
    """
    Looks for background.jpg / .jpeg / .png / .webp next to app.py.
    If found, it is embedded as the page background.
    Otherwise a cinematic gradient is used.
    """
    for name in ("background.jpg", "background.jpeg",
                 "background.png", "background.webp"):
        path = os.path.join(BASE_DIR, name)
        if os.path.exists(path):
            mime = mimetypes.guess_type(path)[0] or "image/jpeg"
            with open(path, "rb") as f:
                data = base64.b64encode(f.read()).decode()
            return (
                "linear-gradient(180deg, rgba(7,7,13,0.78), rgba(7,7,13,0.92)), "
                f"url('data:{mime};base64,{data}')"
            )
    return ("radial-gradient(circle at 20% 10%, #2A1458 0%, transparent 45%), "
            "radial-gradient(circle at 85% 90%, #0F2A5C 0%, transparent 45%), "
            "linear-gradient(135deg, #07070D, #12102B, #07070D)")


BACKGROUND = get_background_css()


# --------------------------------
# Helpers: movie posters (TMDB)
# --------------------------------

def get_tmdb_key():
    try:
        key = st.secrets.get("TMDB_API_KEY")
        if key:
            return key
    except Exception:
        pass
    return os.environ.get("TMDB_API_KEY", "")


def split_title(movie_title):
    """
    'Matrix, The (1999)' -> ('The Matrix', '1999')
    Works with MovieLens style titles.
    """
    year_match = re.search(r"\((\d{4})\)\s*$", movie_title)
    year = year_match.group(1) if year_match else None

    name = re.sub(r"\s*\(\d{4}\)\s*$", "", movie_title).strip()
    # remove alternate titles like "(Les Misérables)"
    name = re.sub(r"\s*\(.*?\)", "", name).strip()

    article = re.match(r"^(.*), (The|A|An)$", name)
    if article:
        name = f"{article.group(2)} {article.group(1)}"

    return name, year


@st.cache_data(show_spinner=False, ttl=60 * 60 * 24)
def fetch_poster(movie_title, api_key):
    """Returns a poster URL or None."""
    if not api_key:
        return None

    name, year = split_title(movie_title)
    params = {"api_key": api_key, "query": name}
    if year:
        params["year"] = year

    try:
        r = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            params=params,
            timeout=6
        )
        results = r.json().get("results", [])

        # retry without year if nothing found
        if not results and year:
            params.pop("year")
            r = requests.get(
                "https://api.themoviedb.org/3/search/movie",
                params=params,
                timeout=6
            )
            results = r.json().get("results", [])

        for item in results:
            if item.get("poster_path"):
                return f"https://image.tmdb.org/t/p/w500{item['poster_path']}"
    except Exception:
        pass

    return None


# --------------------------------
# Dark Theme + Animations
# --------------------------------

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {{
    font-family: 'Poppins', sans-serif;
}}

/* ---------- Background image ---------- */
.stApp {{
    background: {BACKGROUND};
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #F8FAFC;
}}

/* soft floating glow */
.stApp::before, .stApp::after {{
    content: "";
    position: fixed;
    border-radius: 50%;
    filter: blur(100px);
    opacity: 0.25;
    z-index: 0;
    pointer-events: none;
}}
.stApp::before {{
    width: 360px; height: 360px;
    background: #9333EA;
    top: -80px; left: -80px;
    animation: floatA 14s ease-in-out infinite;
}}
.stApp::after {{
    width: 320px; height: 320px;
    background: #2563EB;
    bottom: -80px; right: -60px;
    animation: floatB 17s ease-in-out infinite;
}}
@keyframes floatA {{
    0%, 100% {{ transform: translate(0, 0); }}
    50%      {{ transform: translate(120px, 90px); }}
}}
@keyframes floatB {{
    0%, 100% {{ transform: translate(0, 0); }}
    50%      {{ transform: translate(-130px, -80px); }}
}}

header, [data-testid="stHeader"] {{ background: transparent !important; }}
#MainMenu, footer {{ visibility: hidden; }}

.block-container {{
    padding-top: 2rem;
    max-width: 1250px;
    position: relative;
    z-index: 1;
}}

/* ---------- Hero ---------- */
.hero {{
    text-align: center;
    padding: 45px 15px 30px 15px;
    animation: fadeUp 0.9s ease both;
}}

.hero h1 {{
    font-size: 52px;
    font-weight: 800;
    color: #FFFFFF;
    margin-bottom: 10px;
    letter-spacing: -1px;
    text-shadow: 0 4px 30px rgba(0,0,0,0.6);
}}

.hero h1 span {{
    background: linear-gradient(90deg, #A855F7, #EC4899, #6366F1, #A855F7);
    background-size: 300% 100%;
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 5s linear infinite;
}}

@keyframes shimmer {{
    0%   {{ background-position: 0% 50%; }}
    100% {{ background-position: 300% 50%; }}
}}

.hero p {{
    font-size: 17px;
    color: #D4D4D8;
    margin: 4px 0;
}}
.hero p:nth-of-type(1) {{ animation: fadeUp 0.9s 0.2s ease both; }}
.hero p:nth-of-type(2) {{ animation: fadeUp 0.9s 0.4s ease both; }}

@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(24px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}

.section-title {{
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
    animation: fadeUp 0.7s ease both;
}}

/* ---------- Select box ---------- */
div[data-baseweb="select"] > div {{
    background-color: rgba(23, 23, 37, 0.9);
    border: 1px solid #393953;
    border-radius: 12px;
    color: white;
    transition: all 0.3s ease;
}}
div[data-baseweb="select"] > div:hover,
div[data-baseweb="select"] > div:focus-within {{
    border-color: #A855F7;
    box-shadow: 0 0 0 3px #A855F733, 0 0 25px #A855F733;
}}
ul[role="listbox"] {{ background: #171725 !important; }}
li[role="option"]:hover {{ background: #2A2145 !important; }}

/* ---------- Button ---------- */
div.stButton > button {{
    background: linear-gradient(90deg, #9333EA, #6D28D9, #9333EA);
    background-size: 200% 100%;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-size: 16px;
    font-weight: 700;
    transition: all 0.35s ease;
    width: 100%;
    animation: pulseGlow 2.6s ease-in-out infinite;
}}
div.stButton > button:hover {{
    background-position: 100% 0;
    transform: translateY(-3px) scale(1.01);
    box-shadow: 0 8px 28px #9333EA77;
    color: white;
}}
div.stButton > button:active {{ transform: scale(0.98); }}

@keyframes pulseGlow {{
    0%, 100% {{ box-shadow: 0 0 0 0 #9333EA55; }}
    50%      {{ box-shadow: 0 0 22px 4px #9333EA55; }}
}}

/* ---------- Movie cards ---------- */
.movie-card {{
    position: relative;
    background: rgba(20, 20, 31, 0.88);
    border: 1px solid #292940;
    border-radius: 14px;
    overflow: hidden;
    margin-bottom: 22px;
    opacity: 0;
    animation: cardIn 0.7s cubic-bezier(.2,.8,.2,1) forwards;
    transition: transform 0.35s ease, border-color 0.35s ease, box-shadow 0.35s ease;
    backdrop-filter: blur(6px);
}}
.movie-card:hover {{
    border-color: #A855F7;
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 16px 40px #9333EA55;
}}

@keyframes cardIn {{
    from {{ opacity: 0; transform: translateY(35px) scale(0.94); }}
    to   {{ opacity: 1; transform: translateY(0) scale(1); }}
}}

.poster-wrap {{
    position: relative;
    width: 100%;
    aspect-ratio: 2 / 3;
    overflow: hidden;
    background: linear-gradient(160deg, #2A1458, #14142B);
}}

.poster-wrap img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.6s ease;
}}
.movie-card:hover .poster-wrap img {{ transform: scale(1.08); }}

/* light sweep on hover */
.poster-wrap::after {{
    content: "";
    position: absolute;
    top: 0; left: -120%;
    width: 60%; height: 100%;
    background: linear-gradient(120deg, transparent, #ffffff30, transparent);
    transform: skewX(-20deg);
    pointer-events: none;
}}
.movie-card:hover .poster-wrap::after {{ animation: sweep 0.9s ease; }}
@keyframes sweep {{ to {{ left: 160%; }} }}

.no-poster {{
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 14px;
    color: #C4B5FD;
    font-size: 36px;
    gap: 10px;
}}
.no-poster span {{
    font-size: 13px;
    font-weight: 600;
    color: #E4E4E7;
}}

.card-body {{
    padding: 12px 13px 14px 13px;
}}

.movie-title {{
    color: #FFFFFF;
    font-size: 14px;
    font-weight: 700;
    line-height: 1.35;
    margin-bottom: 4px;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}}

.movie-info {{
    color: #A1A1AA;
    font-size: 12px;
}}

div[data-testid="stSpinner"] {{ color: #C4B5FD; }}
hr {{ border-color: #2A2A40 !important; }}

.footer {{
    text-align: center;
    color: #A1A1AA;
    padding: 35px 0 10px 0;
    font-size: 13px;
    animation: fadeUp 1s ease both;
}}
</style>
""", unsafe_allow_html=True)


# --------------------------------
# Hero Section
# --------------------------------

st.markdown("""
<div class="hero">
    <h1>Discover Your Next <span>Favourite Movie.</span></h1>
    <p>Every great movie leads to another.</p>
    <p>Choose a movie you love. We'll find 10 movies worth watching next.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# Movie Selection
# --------------------------------

st.markdown('<div class="section-title">🎥 Choose Your Movie</div>',
            unsafe_allow_html=True)

movie_list = sorted(movies["title"].dropna().unique().tolist())

selected_movie = st.selectbox(
    "Search or select a movie",
    movie_list,
    index=None,
    placeholder="Type a movie name..."
)

st.write("")


# --------------------------------
# Recommendation Button
# --------------------------------

if st.button("✨ Find My Next Watch", use_container_width=True):

    if selected_movie is None:
        st.warning("Please select a movie first.")

    else:
        with st.spinner("🎬 Searching for movies you'll love..."):
            recommendations = recommend_movie(
                selected_movie,
                num_recommendations=10
            )

            # fetch all posters in parallel
            api_key = get_tmdb_key()
            titles = [title for title, _ in recommendations]
            with ThreadPoolExecutor(max_workers=10) as pool:
                posters = list(pool.map(
                    lambda t: fetch_poster(t, api_key), titles
                ))

        st.session_state["recommendations"] = recommendations
        st.session_state["posters"] = dict(zip(titles, posters))
        st.session_state["selected_movie"] = selected_movie


# --------------------------------
# Display Recommendations
# --------------------------------

if "recommendations" in st.session_state:

    st.markdown("---")

    st.markdown(
        f'<div class="section-title">🍿 Movies Similar to '
        f'{html.escape(st.session_state["selected_movie"])}</div>',
        unsafe_allow_html=True
    )

    recommendations = st.session_state["recommendations"]
    posters = st.session_state.get("posters", {})

    if not recommendations:
        st.info("No recommendations found.")

    else:
        if not get_tmdb_key():
            st.caption(
                "Add your free TMDB API key (TMDB_API_KEY) to show movie posters."
            )

        # Five cards per row
        for row_start in range(0, len(recommendations), 5):

            row_movies = recommendations[row_start:row_start + 5]
            columns = st.columns(5)

            for i, (col, (movie_title, _score)) in enumerate(zip(columns, row_movies)):

                name, year = split_title(movie_title)
                safe_name = html.escape(name)
                poster_url = posters.get(movie_title)
                delay = (row_start + i + 1) * 0.12  # staggered entrance

                if poster_url:
                    poster_html = (
                        f'<img src="{html.escape(poster_url)}" '
                        f'alt="{safe_name}" loading="lazy">'
                    )
                else:
                    poster_html = (
                        f'<div class="no-poster">🎬<span>{safe_name}</span></div>'
                    )

                with col:
                    poster_url = get_movie_poster(movie_title)

        if poster_url:
            st.image(poster_url, use_container_width=True)
        else:
            st.markdown(
                """
                <div style="
                    height: 250px;
                    background: #24183D;
                    border-radius: 10px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 55px;
                ">
                    🎬
                </div>
                """,
                unsafe_allow_html=True
            )

        # Extract movie release year
        import re

        year_match = re.search(
            r"\((\d{4})\)",
            movie_title
        )

        year = year_match.group(1) if year_match else "N/A"

        # Display movie details
        st.markdown(
            f"""
            <div class="movie-card">
                <div class="movie-title">{movie_title}</div>
                <div class="movie-info">Release: {year}</div>
                <div class="movie-info">
                    Similarity: {score:.2f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )



# --------------------------------
# Footer
# --------------------------------

st.markdown("""
<div class="footer">
    MovieFlix | Discover movies. Explore stories. Enjoy cinema.
</div>
""", unsafe_allow_html=True)
