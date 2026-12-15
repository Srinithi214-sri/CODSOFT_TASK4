# 🎬 MovieFlix – Movie Recommendation System

A Python-based movie recommendation system that suggests similar movies based on user-selected movie preferences using **Content-Based Filtering**.

MovieFlix uses Machine Learning techniques such as TF-IDF Vectorization and Cosine Similarity to identify movies with similar genres. It provides an interactive interface built with Streamlit, displaying movie posters, genres, and average ratings.

## ✨ Features

- **Movie Selection:** Search and select a movie from the available dataset.
- **Content-Based Recommendations:** Recommends 10 movies based on the selected movie's genres.
- **TF-IDF Vectorization:** Converts movie genres into numerical feature vectors.
- **Cosine Similarity:** Measures similarity between movies.
- **Movie Posters:** Fetches movie posters dynamically using the TMDB API.
- **Average Ratings:** Displays average user ratings for recommended movies.
- **Genre Information:** Shows the genres of each recommended movie.
- **Interactive UI:** User-friendly interface developed using Streamlit.
- **Dark Cinematic Theme:** Provides an attractive movie-browsing experience.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Dataset handling and processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF Vectorizer | Genre feature extraction |
| Cosine Similarity | Movie similarity calculation |
| Streamlit | Interactive web interface |
| TMDB API | Movie poster retrieval |

## 🧠 Recommendation Approach

MovieFlix uses **Content-Based Filtering**.

The recommendation process follows these steps:

1. Load movie information from the MovieLens dataset.
2. Extract movie genres.
3. Apply TF-IDF Vectorization to convert genres into numerical vectors.
4. Calculate similarity between movies using Cosine Similarity.
5. Identify the top 10 movies similar to the selected movie.
6. Display recommendations with their posters, genres, and average ratings.

### How Cosine Similarity Works

Cosine Similarity measures the similarity between two movie feature vectors.

A higher similarity score indicates that two movies have more similar genre features.

## 📂 Project Structure

```text
MovieRecommendationSystem/
│
├── app.py
├── recommender.py
├── poster_service.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── secrets.toml
│
└── data/
    ├── movies.csv
    └── ratings.csv
```

## 📊 Dataset

This project uses the **MovieLens Small Dataset**.

It contains:

- `movies.csv` – Movie IDs, titles, and genres.
- `ratings.csv` – User IDs, movie IDs, ratings, and timestamps.

The dataset is used to calculate movie average ratings and generate content-based recommendations.

Dataset source: https://grouplens.org/datasets/movielens/

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Srinithi214-sri/CODSOFT_TASK4.git
```

### 2. Navigate to the project folder

```bash
cd CODSOFT_TASK4
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure TMDB API

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add your TMDB API key:

```toml
TMDB_API_KEY = "your_tmdb_api_key"
```

Get your API key from: https://www.themoviedb.org/

**Important:** Never upload your API key or `secrets.toml` file to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🖥️ Application Workflow

1. Open the MovieFlix application.
2. Select a movie from the search or dropdown option.
3. Click the recommendation button.
4. View 10 recommended movies.
5. Explore movie posters, genres, and average ratings.

## 🎯 Project Objective

The main objective of MovieFlix is to demonstrate how Machine Learning techniques can be used to build a content-based movie recommendation system.

It helps users discover movies similar to their selected preferences through an interactive web application.

## 🚀 Future Enhancements

- Implement collaborative filtering.
- Introduce personalized recommendations based on user watch history.
- Add movie search filters based on genres and ratings.
- Provide detailed movie information.
- Improve recommendation accuracy using additional movie features.

## 👩‍💻 Author

**Srinithi**

GitHub: https://github.com/Srinithi214-sri

## 📌 Acknowledgements

- [MovieLens Dataset – GroupLens](https://grouplens.org/datasets/movielens/)
- [The Movie Database (TMDB)](https://www.themoviedb.org/)
- [Streamlit](https://streamlit.io/)
- [Scikit-learn](https://scikit-learn.org/)

---

**Developed as part of CODSOFT Internship – Task 4: Movie Recommendation System.**
