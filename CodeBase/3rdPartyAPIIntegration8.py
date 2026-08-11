from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

@app.get("/posts")
def get_posts():

    # ⭐ External API URL
    # We are requesting data from another service,
    # not from our own database/API.
    url = "https://jsonplaceholder.typicode.com/posts"

    # ⭐ requests.get() sends an HTTP GET request
    # to the external API.
    response = requests.get(url)

    # Convert the JSON response into Python data
    # (here it will be a list of post dictionaries).
    return response.json()

@app.get("/posts/{post_id}")
def get_post(post_id: int):

    # {post_id} is replaced by the actual ID.
    # Example: /posts/5
    #
    # becomes:
    # https://jsonplaceholder.typicode.com/posts/5

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    # Send GET request to the external API.
    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=404,
            detail="Page not found"
        )
    return response.json()