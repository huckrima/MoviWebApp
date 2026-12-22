"""Local configuration; set OMDB_API_KEY in the environment."""
import os

API_KEY = os.getenv("OMDB_API_KEY", "").strip()
