import pandas as pd

# Load movie dataset
movies = pd.read_csv("data/movies.csv")

# Load ratings dataset
ratings = pd.read_csv("data/ratings.csv")

# Display dataset information
print("MOVIES DATASET")
print("Shape:", movies.shape)
print("Columns:", movies.columns.tolist())
print(movies.head())

print("\nRATINGS DATASET")
print("Shape:", ratings.shape)
print("Columns:", ratings.columns.tolist())
print(ratings.head())


# Check missing values
print("\nMissing values in Movies:")
print(movies.isnull().sum())

print("\nMissing values in Ratings:")
print(ratings.isnull().sum())

# Check duplicate records
print("\nDuplicate movies:", movies.duplicated().sum())
print("Duplicate ratings:", ratings.duplicated().sum())

# Check available genres
print("\nSample genres:")
print(movies["genres"].head(10).tolist())


# Preprocess movie genres

movies["genres"] = movies["genres"].str.replace(
    "|", " ", regex=False
)

# Display processed movie data
print("\nProcessed Movie Genres:")
print(movies[["title", "genres"]].head(10))

