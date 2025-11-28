
from flask import Flask, render_template, request
from recommender import load_data_and_model, get_recommendations, get_random_movie

app = Flask(__name__)

# Load model and data once at startup
movies_df, model_data = load_data_and_model()


@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = None
    query_title = None
    error_message = None

    if request.method == "POST":
        if "surprise_me" in request.form:
            query_title = get_random_movie(movies_df)
        else:
            query_title = request.form.get("movie_title", "").strip()

        if not query_title:
            error_message = "Please enter a movie title."
        else:
            recs = get_recommendations(query_title, movies_df, model_data, top_n=10)
            if recs is None or recs.empty:
                error_message = f"No close match found for '{query_title}'. Try another title."
            else:
                recommendations = recs.to_dict(orient="records")

    return render_template(
        "index.html",
        recommendations=recommendations,
        query_title=query_title,
        error_message=error_message
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    # Debug can be set to False for production
    app.run(host="0.0.0.0", port=5000, debug=True)
