from models import db, User, Movie
from config import API_KEY
import requests


class DataManager:
    def __init__(self):
        self.api_key = API_KEY

    def create_user(self, name):
        new_user = User(name=name)
        db.session.add(new_user)
        db.session.commit()

    def get_users(self):
        return User.query.all()

    def get_movies(self, user_id):
        return Movie.query.filter_by(user_id=user_id).all()

    def get_movie(self, user_id, movie_id):
        movie = Movie.query.filter_by(user_id=user_id, id=movie_id).first()
        return movie

    def add_movie(self, title, user_id):
        title = title.strip()
        if not title or not self.api_key:
            return None
        try:
            result = requests.get(
                "https://www.omdbapi.com/",
                params={"t": title, "apikey": self.api_key},
                timeout=10,
            )
            result.raise_for_status()
            response = result.json()
        except (requests.RequestException, ValueError):
            return None
        if not isinstance(response, dict):
            return None

        if response.get("Response") != "True" or not all(
            response.get(field) for field in ("Title", "Director", "Year", "Poster")
        ):
            return None

        movie = Movie(
            name=response["Title"],
            director=response["Director"],
            year=response["Year"],
            poster_url=response["Poster"],
            plot=response.get("Plot"),
            user_id=user_id
        )
        db.session.add(movie)
        db.session.commit()
        return movie

    def delete_movie(self, user_id, movie_id):
        movie = self.get_movie(user_id, movie_id)
        if movie:
            db.session.delete(movie)
            db.session.commit()
            return True
        return False
