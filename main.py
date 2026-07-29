import requests
import json
from requests.exceptions import HTTPError
from datetime import date, datetime, timedelta
import csv
from utils import get_top_classical_users, get_user_history

def main():
    num_users = 50
    num_days = 30
    game_mode = "classical"
    file_name = "30day_classical_history.csv"

    usernames = get_top_classical_users(num_users, game_mode)

    with open(file_name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Username", "Date", "Rating"])

    for x in range(num_users):
        username = usernames[x]
        history = get_user_history(username, num_days, game_mode)

        with open(file_name, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for entry_date, rating in history:
                writer.writerow([username, entry_date, rating])

            writer.writerow([])

if __name__ == "__main__":
    main()