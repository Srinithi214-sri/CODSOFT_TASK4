import streamlit as st
from recommender import movies, recommend_movie
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬"
)

st.title("🎬 Movie Recommendation System")
st.write("Find movies similar to your favourite movie!")


movie_list = movies["title"].tolist()

selected_movie = st.selectbox(
    "Select a movie:",
    movie_list
)


if st.button("Recommend Movies"):

    recommendations = recommend_movie(selected_movie)

    st.subheader("Recommended Movies")

    for movie, score in recommendations:
        st.write(f"🎥 {movie} - Similarity: {score:.2f}")
