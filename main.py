from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse

app = FastAPI(title="Recruto Test Case", version="1.0.0")

@app.get("/", response_class=PlainTextResponse)
def hello(
    name: str = Query("Recruto"),
    message: str = Query("Давай дружить"),
):
    name = name.strip()
    message = message.strip()
    return f"Hello {name}! {message}"
