import os
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pyrogram import Client

API_ID = int(os.environ.get("API_ID", 0))
API_HASH = os.environ.get("API_HASH", "")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

app = FastAPI()

bot = Client("manager_bot_session", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_event("startup")
async def startup():
    await bot.start()

@app.on_event("shutdown")
async def shutdown():
    await bot.stop()

@app.get("/")
def root():
    return {"status": "Server is running"}

@app.get("/stream/{file_id}")
async def stream_audio(file_id: str):
    async def file_generator():
        async for chunk in bot.stream_media(message=file_id):
            yield chunk
    return StreamingResponse(file_generator(), media_type="audio/mpeg")
