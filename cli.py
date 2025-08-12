from dotenv import load_dotenv
import os
import requests
from openai import OpenAI

load_dotenv()  # Charge les variables du fichier .env

base_url = os.getenv("ALBERT_API_BASE")
api_key = os.getenv("ALBERT_API_KEY")
client = OpenAI(base_url=base_url, api_key=api_key)

# get the list of available models
response = client.models.list()

# get an audio model (type: automatic-speech-recognition)
model = [model for model in response.data if model.type == "automatic-speech-recognition"][0].id
print(model)

import argparse

# Ajout de l'argument pour le fichier audio
parser = argparse.ArgumentParser(description="Transcrire un fichier audio.")
parser.add_argument("audio_file", type=str, help="Chemin vers le fichier audio à transcrire.")
args = parser.parse_args()

# transcript the audio file
with open(args.audio_file, "rb") as audio_file:
    data = {
        "model": model,
        "file": (args.audio_file, audio_file.read(), "audio/mp3"),
        "language": "fr",
        "response_format": "json",
        "temperature": 0.2,
    }

response = client.audio.transcriptions.create(**data)
transcription_chunks = response.chunks

import os

# Extraire le nom du fichier sans extension
audio_filename = os.path.splitext(os.path.basename(args.audio_file))[0]
output_file_path = f"data/{audio_filename}.txt"

with open(output_file_path, "w") as output_file:
    for chunk in transcription_chunks:
        output_file.write(f"[{chunk['timestamp'][0]} - {chunk['timestamp'][1]}] {chunk['text']}\n")
