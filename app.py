from flask import Flask, render_template, request
from recommender import MovieRecommender
import pandas as pd
import requests
import re

app = Flask(__name__)

OMDB_API_KEY = "d1ac28f9"   # your key

movies_file = "movies.csv"
recommender = MovieRecommender(movies_file)
movies = pd.read_csv(movies_file)


def clean_title(title):
    return re.sub(r"\(\d{4}\)", "", title).strip()


def fetch_poster(title):
    cleaned = clean_title(title)

    url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t={cleaned}"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("Response") == "True" and data.get("Poster") != "N/A":
            return data["Poster"]
        else:
            return "https://via.placeholder.com/300x450/222/ffffff?text=No+Image"
    except:
        return "https://via.placeholder.com/300x450/222/ffffff?text=No+Image"


@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = []

    if request.method == "POST":
        selected_movie = request.form.get("movie")
        recs = recommender.recommend(selected_movie)

        for movie in recs:
            recommendations.append({
                "title": movie,
                "poster": fetch_poster(movie)
            })

    return render_template("index.html",
                           movies=movies["title"].values,
                           recommendations=recommendations)


if __name__ == "__main__":
    app.run(debug=True)