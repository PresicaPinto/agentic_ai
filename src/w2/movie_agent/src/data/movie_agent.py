import json
from pathlib import Path
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class MovieAgent:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.movies = self.load_movies()

    def load_movies(self):
        if not self.data_path.exists():
            return []
        with open(self.data_path, "r") as file:
            return json.load(file)

    def save_movies(self):
        with open(self.data_path, "w") as file:
            json.dump(self.movies, file, indent=2)

    def add_movie(self, title, genre, rating, year, watched=False):
        movie = {
            "title": title,
            "genre": genre,
            "rating": rating,
            "year": year,
            "watched": watched
        }
        self.movies.append(movie)
        self.save_movies()

    def list_movies(self):
        return self.movies

    def search_by_genre(self, genre):
        return [
            movie for movie in self.movies
            if movie["genre"].lower() == genre.lower()
        ]

    def recommend(self, min_rating=8):
        return [
            movie for movie in self.movies
            if movie["rating"] >= min_rating
        ]

    def fetch_movie_details(self, title):
        api_key = os.getenv("MOVIE_API_KEY")
        base_url = os.getenv("MOVIE_API_BASE_URL")

        if not api_key or not base_url:
            print("Error: API credentials not found in .env file")
            return None

        # OMDb API requires the API key as a query parameter
        url = base_url
        params = {
            "t": title,
            "apikey": api_key
        }

        try:
            # Debug: print the URL being called
            full_url = requests.Request('GET', url, params=params).prepare().url
            print(f"DEBUG: Calling API: {full_url}")

            response = requests.get(url, params=params, timeout=5)

            if response.status_code != 200:
                print(f"Error: API returned status code {response.status_code}")
                return None

            data = response.json()

            if data.get("Response") == "False":
                print(f"Movie not found: {data.get('Error', 'Unknown error')}")
                return None

            return {
                "title": data.get("Title"),
                "genre": data.get("Genre"),
                "rating": float(data.get("imdbRating", 0)) if data.get("imdbRating") != "N/A" else 0,
                "year": int(data.get("Year", 0)),
                "watched": False,
                "plot": data.get("Plot"),
                "director": data.get("Director"),
                "actors": data.get("Actors")
            }

        except requests.exceptions.RequestException as e:
            print(f"Error fetching movie: {e}")
            return None
        except (ValueError, KeyError) as e:
            print(f"Error parsing movie data: {e}")
            return None


# ---------------- MAIN PROGRAM ---------------- #

if __name__ == "__main__":
    agent = MovieAgent("data/movies.json")

    movie_name = input("\nEnter a movie name to fetch details: ")

    movie = agent.fetch_movie_details(movie_name)

    if movie:
        print("\n✅ Movie found from OMDb API:")
        print(f"Title: {movie['title']}")
        print(f"Year: {movie['year']}")
        print(f"Genre: {movie['genre']}")
        print(f"Rating: {movie['rating']}/10")
        print(f"Director: {movie['director']}")
        print(f"Actors: {movie['actors']}")
        print(f"Plot: {movie['plot']}")
    else:
        print("\n❌ Movie not found in external source")
