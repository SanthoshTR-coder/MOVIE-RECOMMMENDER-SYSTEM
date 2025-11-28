
# Movie Recommendation System (Flask + ML)

Mini-project in the **Big Data** domain using a **Movie Recommendation System**.

## 1. Tech Stack

- Backend: Python, Flask
- Frontend: HTML, CSS
- ML: scikit-learn (TF-IDF + cosine similarity)
- Data: Sample MovieLens-style dataset (`data/movies.csv`, `data/ratings.csv`)

## 2. Project Structure

```text
movie_recommender_flask/
├── app.py                 # Flask entry point
├── recommender.py         # ML model and recommendation logic
├── data/
│   ├── movies.csv         # Sample movies dataset
│   └── ratings.csv        # Sample ratings dataset
├── templates/
│   ├── base.html
│   ├── index.html
│   └── about.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── docs/
    ├── project_report_outline.md
    └── presentation_slides_outline.md
```

## 3. How to Run

### Step 1: Create and activate virtual environment (recommended)

```bash
cd movie_recommender_flask

# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install dependencies

```bash
pip install flask pandas scikit-learn
```

### Step 3: Run the Flask app

```bash
python app.py
```

Then open your browser and go to:

```text
http://127.0.0.1:5000/
```

## 4. How It Works

1. **Data Loading**
   - `movies.csv` contains `movieId`, `title`, `genres`
   - `ratings.csv` contains `userId`, `movieId`, `rating`, `timestamp`
2. **Feature Engineering**
   - Genres are cleaned (replace `|` with spaces) and used as text features.
3. **Model**
   - TF-IDF vectorization on genres.
   - Cosine similarity to measure how similar two movies are.
4. **Prediction**
   - User enters movie title.
   - System finds closest matching title using fuzzy matching.
   - Returns top-N most similar movies, with average rating and rating count.

## 5. Scaling to Real Big Data

For big-data flavor (can be explained in viva):

- Replace sample CSVs with full **MovieLens** dataset (100k / 1M / 10M ratings).
- Use **Apache Spark** or **PySpark** to:
  - Preprocess ratings and movies.
  - Compute rating statistics in distributed way.
- Store processed data in:
  - HDFS / distributed file system
  - or a NoSQL store (MongoDB, Cassandra).
- Flask still uses the preprocessed data for fast recommendations.

You can mention this extension in your report and presentation to show **Big Data relevance**.

## 6. Viva Points

- What is a recommendation system? (content-based vs collaborative)
- Why TF-IDF for genres?
- What is cosine similarity?
- How can this be extended to use user-based or item-based collaborative filtering?
- How to scale with big-data frameworks like Spark / Hadoop.
