
import os
import random
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from difflib import get_close_matches

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
MOVIES_FILE = os.path.join(DATA_DIR, "movies.csv")
RATINGS_FILE = os.path.join(DATA_DIR, "ratings.csv")


def load_data_and_model():
    """
    Load movies and ratings, build a simple content-based recommendation model.
    Returns:
        movies_df: DataFrame with movie information and rating stats
        model_data: dict with TF-IDF matrix and similarity matrix
    """
    movies = pd.read_csv(MOVIES_FILE,  encoding='latin-1')
    ratings = pd.read_csv(RATINGS_FILE, encoding='latin-1')

    # Aggregate ratings: mean rating and rating count per movie
    rating_stats = ratings.groupby("movieId")["rating"].agg(["mean", "count"]).reset_index()
    rating_stats.rename(columns={"mean": "avg_rating", "count": "rating_count"}, inplace=True)

    # Merge with movies
    movies_df = pd.merge(movies, rating_stats, on="movieId", how="left")
    movies_df["avg_rating"] = movies_df["avg_rating"].fillna(0)
    movies_df["rating_count"] = movies_df["rating_count"].fillna(0)

    # Content-based: use genres text
    movies_df["genres_clean"] = movies_df["genres"].fillna("").str.replace("|", " ", regex=False)

    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(movies_df["genres_clean"])

    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

    model_data = {
        "tfidf": tfidf,
        "tfidf_matrix": tfidf_matrix,
        "cosine_sim": cosine_sim
    }

    return movies_df, model_data


def _find_closest_title(title, movies_df):
    """
    Use difflib to find the closest matching movie title.
    """
    all_titles = movies_df["title"].tolist()
    matches = get_close_matches(title, all_titles, n=1, cutoff=0.6)
    if matches:
        return matches[0]
    return None


def get_random_movie(movies_df):
    """
    Return a random movie title from the dataset.
    """
    return random.choice(movies_df["title"].tolist())


def get_recommendations(title, movies_df, model_data, top_n=10):
    """
    Given a movie title, return top_n similar movies based on genre similarity.
    """
    cosine_sim = model_data["cosine_sim"]

    # Find closest matching title
    best_title = _find_closest_title(title, movies_df)
    if best_title is None:
        return None

    # Get index of the movie
    idx = movies_df.index[movies_df["title"] == best_title][0]

    # Compute similarity scores
    sim_scores = list(enumerate(cosine_sim[idx]))
    # Sort movies by similarity score
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    # Skip the first one (it's the movie itself)
    sim_scores = sim_scores[1: top_n + 1]

    movie_indices = [i[0] for i in sim_scores]

    result = movies_df.iloc[movie_indices][["title", "genres", "avg_rating", "rating_count"]].copy()
    result["similarity_score"] = [round(score, 3) for _, score in sim_scores]

    return result
