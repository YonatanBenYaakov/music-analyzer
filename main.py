from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from db import init_db, save_song, save_notes
from downloader import download_song
from separator import separate_audio
from analyzer import analyze_audio

import os

app = FastAPI()

init_db()


@app.get("/", response_class=HTMLResponse)
def home():
    with open("web/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/analyze")
def analyze(song_name: str = Form(...)):

    # 1. download
    file_path = download_song(song_name)

    # 2. separate
    folder = separate_audio(file_path)

    # find vocals
    vocals = None
    for root, _, files in os.walk(folder):
        if "vocals.wav" in files:
            vocals = os.path.join(root, "vocals.wav")

    # 3. analyze
    notes = analyze_audio(vocals)

    # 4. save
    song_id = save_song(song_name, file_path)
    save_notes(song_id, notes)

    return {
        "song": song_name,
        "notes": notes[:50]
    }