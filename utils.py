import requests
import json
from requests.exceptions import HTTPError
from datetime import date, datetime, timedelta
import csv

def get_top_classical_users():
    num_players = 50
    game_mode = "classical"

    response = requests.get(f"https://lichess.org/api/player/top/{num_players}/{game_mode}")
    response.raise_for_status()

    data = response.json()
    users = data["users"]

    classical_usernames = [user["username"] for user in users]

    with open("top_50_classical.txt", "w", encoding="utf-8") as f:
        for username in classical_usernames:
            f.write(username + "\n")
    
    return classical_usernames