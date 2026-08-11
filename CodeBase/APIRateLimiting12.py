from fastapi import FastAPI, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse


app = FastAPI()


# ==========================================================
# RATE LIMITER SETUP
# ==========================================================

# ⭐ Limiter needs a way to identify each client.
# get_remote_address() identifies the client using its IP address.
#
# So the limit is applied separately to different IP addresses.
limiter = Limiter(key_func=get_remote_address)


# ⭐ Attach the limiter to the FastAPI application.
# SlowAPI uses app.state to access the limiter.
app.state.limiter = limiter


# ==========================================================
# ERROR HANDLER
# ==========================================================

# ⭐ This handler runs automatically when a client
# exceeds the defined rate limit.

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(
    request: Request,
    exc: RateLimitExceeded
):

    # HTTP 429 = Too Many Requests
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Too many requests"
        }
    )


# ==========================================================
# RATE LIMITED API
# ==========================================================

@app.get("/data")

# ⭐ Apply a rate limit to this specific endpoint.
# "5/minute" means:
# → Maximum 5 requests per minute from one client/IP.
#
# After the limit is exceeded, SlowAPI raises
# RateLimitExceeded, which is handled above.
@limiter.limit("5/minute")
def get_data(request: Request):

    # ⭐ request is required by SlowAPI to identify
    # the incoming request/client for rate limiting.

    return {
        "message": "Success"
    }