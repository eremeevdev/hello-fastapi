import logging

from fastapi import FastAPI, Request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("app")

app = FastAPI()


@app.post("/")
async def log_text(request: Request):
    body = await request.body()
    text = body.decode("utf-8", errors="replace")
    logger.info("received: %s", text)
    return {"status": "ok"}
