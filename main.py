import requests
import json
from requests.exceptions import HTTPError
from datetime import date, datetime, timedelta
import csv
from utils import get_top_classical_users

def main():
    usernames = get_top_classical_users()
    print(usernames)


if __name__ == "__main__":
    main()