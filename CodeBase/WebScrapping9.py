from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news():

    # ⭐ Fetch the HTML page from the third-party website.
    url = "https://indianexpress.com/"
    response = requests.get(url)

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    # List to store the extracted news titles.
    title = []

    # ⭐ Find all <a> tags having this specific CSS class.
    #
    # The class identifies the HTML elements containing
    # the news headlines we want(Web Scrapping)
    for item in soup.find_all(
        "a",
        class_="topblockNews__sidebarLink"
    ):
        # item.text extracts the text inside the <a> tag.
        title.append(item.text)

    # Return only the first 5 extracted headlines.
    return {
        "news": title[:5]
    }