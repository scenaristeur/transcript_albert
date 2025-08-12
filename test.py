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

# download an audio file
url = "https://www.lightbulblanguages.co.uk/resources/audio/animal%20qu.mp3"
response = requests.request("GET", url)

# transcript the audio file
data = {
    "model": model,
    "file": ("./audio.mp3", response.content, "audio/mp3"),
    "language": "fr",
    "response_format": "json",
    "temperature": 0.2,
}

response = client.audio.transcriptions.create(**data)
print(response.text)