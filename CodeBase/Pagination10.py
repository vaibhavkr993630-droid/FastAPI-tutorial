#PAGINATION CAN BE USED AT SEVERAL PLACES ,HERE WE ARE USING IT ON DATA GOT FROM WEB SCRAPPING
#IDEWA:STORING WHOLE DATA IN TITLE AND THEN APPLYING PAGINATION ON IT by title[start:end]

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news(  page: int = 1,limit: int = 5
    # ⭐ PAGINATION:
    # page = which page the client wants
    # limit = how many items should be shown per page
    #
    # Example:
    # /news?page=2&limit=5
    # → give me page 2 with 5 news items
):

    # Fetch the webpage
    url = "https://news.ycombinator.com/"
    response = requests.get(url)

    # Parse the webpage HTML
    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    # Store scraped news titles
    title = []

    # Find the HTML elements containing news titles
    for item in soup.find_all(
        "span",
        class_="titleline"
    ):
        title.append(item.text)


    # ======================================================
    # ⭐ PAGINATION
    # ======================================================

    # Calculate the starting index for the requested page.
    #
    # page 1, limit 5 → start = 0
    # page 2, limit 5 → start = 5
    # page 3, limit 5 → start = 10
    start = (page - 1) * limit

    # Calculate the ending index.
    #
    # page 1 → 0 to 5
    # page 2 → 5 to 10
    # page 3 → 10 to 15
    end = start + limit


    return {
        # Tell the client which page was requested.
        "page": page,

        # Tell the client how many items are shown per page.
        "limit": limit,

        # Total number of scraped news items
        "total": len(title),

        # Return only the data belonging to the requested page.
        "data": title[start:end]
    }