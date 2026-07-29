import os
import requests
import json
from requests.exceptions import HTTPError
from datetime import date, datetime, timedelta
import csv

def get_top_classical_users(num_users: str, game_mode:str):

    response = requests.get(f"https://lichess.org/api/player/top/{num_users}/{game_mode}")
    response.raise_for_status()

    data = response.json()
    users = data["users"]

    classical_usernames = [user["username"] for user in users]

    with open("top_50_classical.txt", "w", encoding="utf-8") as f:
        for username in classical_usernames:
            f.write(username + "\n")
    
    return classical_usernames

def build_rating_map(user_classical_history:list):
    map = {}
    for date_entry in user_classical_history:
        year, month, day, rating = date_entry
        month += 1

        curr_date = date(year, month, day)
        map[curr_date] = rating

    return map

def build_30day_history(start_date:datetime, user_date_rating_map:dict, prev_rating:int, num_days:int):
    data = []
    for _ in range(num_days):
        if (start_date in user_date_rating_map):
            prev_rating = curr_rating = user_date_rating_map[start_date]
            data.append([start_date, curr_rating])

        else:
            curr_rating = prev_rating
            data.append([start_date, curr_rating])

        start_date += timedelta(days=1)

    return data

def get_user_history(username:str, num_days:int, game_mode:str):
    response = requests.get(f"https://lichess.org/api/user/{username}/rating-history")
    response.raise_for_status()

    data = response.json()

    user_classical_history = []
    for entry in data:
        curr_mode = entry["name"]

        if curr_mode.lower() == game_mode:
            user_classical_history = entry["points"]
            break

    user_date_rating_map = build_rating_map(user_classical_history)

    end_date = date.today()
    start_date = end_date - timedelta(days=(num_days - 1))
    
    prev_rating = None
    user_30day_history = []

    for day in sorted(user_date_rating_map.keys()):
        if day < start_date:
            prev_rating = user_date_rating_map[day]
        else:
            user_30day_history = build_30day_history(start_date, user_date_rating_map, prev_rating, num_days)
            break

    return user_30day_history
    

    


    

    





    