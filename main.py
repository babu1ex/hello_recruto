from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
import urllib.parse

app = FastAPI(title="Recruto Test Case", version="1.0.0")

@app.get("/", response_class=PlainTextResponse)
def hello(
    name: str = Query("Recruto"),
    message: str = Query("Давай дружить"),
):
    name = urllib.parse.unquote(urllib.parse.unquote(name)).strip()
    message = urllib.parse.unquote(urllib.parse.unquote(message)).strip()
    return f"Hello {name}! {message}"
