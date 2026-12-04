import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
# Load movie dataset
movies = pd.read_csv("data/movies.csv")

# Load ratings dataset
ratings = pd.read_csv("data/ratings.csv")

# Display dataset information
# print("MOVIES DATASET")
# print("Shape:", movies.shape)
# print("Columns:", movies.columns.tolist())
# print(movies.head())

# print("\nRATINGS DATASET")
# print("Shape:", ratings.shape)
# print("Columns:", ratings.columns.tolist())
# print(ratings.head())


# Check missing values
# print("\nMissing values in Movies:")
# print(movies.isnull().sum())

# print("\nMissing values in Ratings:")
# print(ratings.isnull().sum())

# # Check duplicate records
# print("\nDuplicate movies:", movies.duplicated().sum())
# print("Duplicate ratings:", ratings.duplicated().sum())

# # Check available genres
# print("\nSample genres:")
# print(movies["genres"].head(10).tolist())

# Preprocess movie genres
movies["genres"] = movies["genres"].str.replace(
    "|", " ", regex=False
)

# Display processed movie data
# print("\nProcessed Movie Genres:")
# print(movies[["title", "genres"]].head(10))

# Convert movie genres into numerical vectors using TF-IDF

tfidf = TfidfVectorizer()

tfidf_matrix = tfidf.fit_transform(movies["genres"])

# Display TF-IDF results
# print("\nTF-IDF Matrix Shape:")
# print(tfidf_matrix.shape)

# print("\nNumber of Features:")
# print(len(tfidf.get_feature_names_out()))

# print("\nSample Features:")
# print(tfidf.get_feature_names_out()[:15])

cosine_sim=cosine_similarity(tfidf_matrix)
# print("\nCosine Similarity Matrix Shape:")
# print(cosine_sim.shape)
# print("\nSimilarity between first two movies:")
# print(cosine_sim[0][1])


# Movie recommendation function

def recommend_movie(movie_title, num_recommendations=5):

    # Find the movie index
    movie_index = movies[movies["title"] == movie_title].index[0]

    # Get similarity scores
    similarity_scores = list(enumerate(cosine_sim[movie_index]))

    # Sort movies by similarity score
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Get top recommended movies
    top_movies = similarity_scores[1:num_recommendations + 1]

    # Display recommended movies
    print(f"\nMovies recommended for: {movie_title}")

    for index, score in top_movies:
        print(movies.iloc[index]["title"], "-", round(score, 3))

# Test recommendation system
if __name__ == "__main__":
    recommend_movie("Toy Story (1995)")


