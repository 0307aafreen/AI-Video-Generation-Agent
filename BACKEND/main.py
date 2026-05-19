from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
import cv2
import numpy as np
from gtts import gTTS
from PIL import Image
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")


class PromptRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {"message": "AI Video Generator PRO Running"}


def generate_script(prompt):
    return [
        f"Introduction: {prompt}",
        "Struggle Phase: Challenges appear",
        "Growth Phase: Hard work continues",
        "Success Phase: Achievement unlocked"
    ]


def generate_voice(text, path):
    tts = gTTS(text=text, lang="en")
    tts.save(path)


def get_bg_image():
    url = "https://picsum.photos/720/480"
    img = Image.open(requests.get(url, stream=True).raw)
    return np.array(img)



def create_video(script, audio_path, output_path):

    width, height = 720, 480
    fps = 2

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    for scene in script:

        bg = get_bg_image()

        bg = cv2.resize(bg, (width, height))

        for _ in range(fps * 3):

            frame = bg.copy()

            cv2.putText(
                frame,
                scene,
                (30, 240),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 0),
                2,
                cv2.LINE_AA
            )

            video.write(frame)

    video.release()
    cv2.destroyAllWindows()



@app.post("/generate-video")
def generate_video(data: PromptRequest):

    os.makedirs("outputs", exist_ok=True)

    prompt = data.prompt

    script = generate_script(prompt)
    full_text = " ".join(script)

  
    voice_path = "outputs/voice.mp3"
    generate_voice(full_text, voice_path)

  
    video_path = "outputs/final_video.mp4"
    create_video(script, voice_path, video_path)

    return {
        "prompt": prompt,
        "script": script,
        "voice_url": "/outputs/voice.mp3",
        "video_url": "/outputs/final_video.mp4"
    }