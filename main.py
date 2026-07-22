import requests
import json
from requests.exceptions import HTTPError
from datetime import date, datetime, timedelta
import csv

def get_usernames():
    response = requests.get("https://lichess.org/api/player/top/50/classical")
    response.raise_for_status()

    data = response.json()
    
    users = data.get("users", [])
    usernames = [user["username"] for user in users]

    return usernames

def get_all_game_history(user:str):
    response = requests.get(f"https://lichess.org/api/user/{user}/rating-history")
    response.raise_for_status()
        
    return response.json()

def get_classical_history(user:str):
    game_history = get_all_game_history(user)

    classical_history = None
    for game_type in game_history:
        if game_type["name"] == "Classical":
            classical_history = game_type["points"]

    return classical_history

def get_classical_dictionary(user_history:list):
    date_to_rating = {}
    for entry in user_history:
        year = entry[0]
        month = entry[1] + 1
        day = entry[2]
        rating = entry[3]
        
        curr_date = date(year, month, day)

        date_to_rating[curr_date] = rating

    return date_to_rating

def get_30day_history(classical_dictionary:dict):
    today = date.today() 
    start = today - timedelta(days=29)

    last_rating = None
    for day in sorted(classical_dictionary.keys()):
        if day < start: 
            last_rating = classical_dictionary[day]

    thirty_day_history = []
    for _ in range(30):
        if (start in classical_dictionary):
            thirty_day_history.append([start, classical_dictionary[start]])
            last_rating = classical_dictionary[start]
        else:
            thirty_day_history.append([start,last_rating])

        start += timedelta(days=1)

    return thirty_day_history

def main():
    users = get_usernames()

    #Task 1
    with open("top_50_classical.txt", "w", encoding="utf-8") as f:
        for user in users:
            f.write(user + "\n")
    
    top_classical = users[0]

    response = requests.get(f"https://lichess.org/api/user/{top_classical}/rating-history")
    response.raise_for_status()
    
    all_game_history = response.json()

    classical_history = None
    for game_type in all_game_history:
        if game_type["name"] == "Classical":
            classical_history = game_type["points"]
    
    today = date.today() 
    start = today - timedelta(days=29)

    date_to_rating = {}
    for entry in classical_history:
        year = entry[0]
        month = entry[1] + 1
        day = entry[2]
        rating = entry[3]
        
        curr_date = date(year, month, day)

        date_to_rating[curr_date] = rating

    last_rating = None
    for day in sorted(date_to_rating.keys()):
        if day < start: 
            last_rating = date_to_rating[day]

    thirty_day_history = []
    for _ in range(30):
        if (start in date_to_rating):
            thirty_day_history.append([start, date_to_rating[start]])
            last_rating = date_to_rating[start]
        else:
            thirty_day_history.append([start,last_rating])

        start += timedelta(days=1)

    #Task 2 + 3
    with open("30day_classical_history.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Username", "Date", "Rating"])

        for user in users:
            user_classical_history = get_classical_history(user)
            user_classical_dictionary = get_classical_dictionary(user_classical_history)
            user_30day_history = get_30day_history(user_classical_dictionary)

            for day in user_30day_history:
                curr_day = day[0].strftime("%Y-%m-%d")
                rating = day[1]
                writer.writerow([user,curr_day,rating])
            writer.writerow([])


if __name__ == "__main__":
    main()