#we can use caching for so many things but here we used it on scrapped data

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import time

app = FastAPI()


# Stores scraped data so we can reuse it without scraping again
cache_data = []

# Stores the time when data was last fetched
last_fetch = 0


@app.get("/news")
def get_news():

    # Needed because we modify these global variables inside the function
    global cache_data, last_fetch

    start = time.time()

    # If cache is empty/older than 60 seconds → fetch fresh data
    if time.time() - last_fetch > 60:

        print("Fetching Fresh Data")

        # Fetch webpage
        url = "https://news.ycombinator.com/"
        response = requests.get(url)

        # Parse the webpage HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Scrape and store the required data in cache
        cache_data = [
            item.text
            for item in soup.find_all()
        ]

        # Record when fresh data was fetched
        last_fetch = time.time()

    else:

        # Cache is still valid → don't scrape again
        print("Using cache Data")

    end = time.time()

    # Measure how long the request took
    time_taken = round(end - start, 4)

    print("Time Taken:", time_taken)

    return {
        "time_taken": time_taken,

        # Return only first 5 cached items
        "data": cache_data[:5]
    }