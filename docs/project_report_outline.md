
# Movie Recommendation System using Big Data Concepts

## 1. Introduction

- Domain: Big Data / Data Analytics / Recommendation Systems
- Objective: To develop a web-based Movie Recommendation System that suggests similar movies based on the input movie title.
- Technologies used: Python, Flask, HTML, CSS, scikit-learn, pandas.

## 2. Problem Statement

Users face difficulty in choosing movies from a very large collection. A recommendation system helps them discover movies based on their interests and viewing history/choices.

## 3. Literature Survey / Existing Systems

- OTT platforms like Netflix, Amazon Prime Video, and Hotstar use recommendation engines.
- Popular approaches:
  - Content-based filtering
  - Collaborative filtering
  - Hybrid methods

## 4. Proposed System

### 4.1 System Architecture

- Client (Browser) → Flask Web Server → ML Model → Recommendation Results
- Data Layer: Movies and ratings dataset (MovieLens-style).

### 4.2 Modules

1. Data Preprocessing Module
2. Feature Extraction Module (TF-IDF on genres)
3. Similarity Computation Module (Cosine similarity)
4. Web Interface Module (Flask + HTML templates)
5. Results & Visualization Module

## 5. Implementation Details

- Language: Python 3
- Framework: Flask
- Libraries: pandas, scikit-learn
- Dataset:
  - `movies.csv` with `movieId`, `title`, `genres`
  - `ratings.csv` with `userId`, `movieId`, `rating`, `timestamp`

### 5.1 Algorithm

1. Load movies and ratings from CSV files.
2. Compute average rating and rating count per movie.
3. Clean genres text and apply TF-IDF vectorizer.
4. Compute cosine similarity matrix for all movies.
5. When user enters a movie title:
   - Find closest matching title.
   - Retrieve similarity scores.
   - Sort and display top-N similar movies.

## 6. Big Data Aspect

- The system can be scaled using:
  - Complete MovieLens dataset (millions of ratings).
  - Apache Spark / PySpark for distributed preprocessing.
  - NoSQL / HDFS for storage.
- Current implementation is a prototype that demonstrates the concept with a subset of data, suitable for mini project execution on a single system.

## 7. Results

- User can search for any movie in the dataset.
- System displays a ranked list of similar movies with:
  - Title
  - Genres
  - Average rating
  - Rating count
  - Similarity score

## 8. Conclusion

- A simple yet effective Movie Recommendation System was built.
- Demonstrates integration of web technologies with machine learning.
- Shows how big-data concepts can be applied for large-scale recommendation tasks.

## 9. Future Enhancements

- Integrate collaborative filtering using user ratings.
- Add user login and personalized watch history.
- Integrate with real-time streaming platforms or APIs.
- Deploy on cloud (AWS / GCP / Azure) for public access.
