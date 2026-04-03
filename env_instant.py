from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import os

app = FastAPI()


@app.get("/env", response_class=HTMLResponse)
def env_instant():
    print("the env_instant function was invocated")

    message = f"""We are running in the {os.environ.get('VERCEL_ENV', '')} environment and the app can be found in this URL: {os.environ.get('VERCEL_URL', '')}"""
    html = f"<html><head><title>Live in an Instant!</title></head><body><p>{message}</p></body></html>"
    print(f"html content should be: {html}")
    return html