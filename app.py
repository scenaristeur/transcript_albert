from flask import Flask, request, render_template, url_for, send_from_directory, jsonify
from dotenv import load_dotenv
import os
import requests
from openai import OpenAI

load_dotenv()  # Charge les variables du fichier .env

base_url = os.getenv("ALBERT_API_BASE")
api_key = os.getenv("ALBERT_API_KEY")
client = OpenAI(base_url=base_url, api_key=api_key)

app = Flask(__name__)

@app.route('/files', methods=['GET'])
def files():
    upload_dir = './uploads'
    files_list = sorted([f for f in os.listdir(upload_dir) if os.path.isfile(os.path.join(upload_dir, f))], key=lambda f: os.path.getmtime(os.path.join(upload_dir, f)), reverse=True)
    return jsonify(files_list)

@app.route('/', methods=['GET', 'POST'])
def index():
    transcription_text = None
    output_filename = None

    if request.method == 'POST':
        if 'audio_file' in request.files:
            audio_file = request.files['audio_file']
            if audio_file:
                audio_file_path = f"./uploads/{audio_file.filename}"
                os.makedirs(os.path.dirname(audio_file_path), exist_ok=True)
                audio_file.save(audio_file_path)

                # get the list of available models
                response = client.models.list()

                # get an audio model (type: automatic-speech-recognition)
                model = [model for model in response.data if model.type == "automatic-speech-recognition"][0].id

                # transcript the audio file
                with open(audio_file_path, "rb") as audio_file:
                    data = {
                        "model": model,
                        "file": (audio_file_path, audio_file.read(), "audio/mp3"),
                        "language": "fr",
                        "response_format": "json",
                        "temperature": 0.2,
                    }

                    response = client.audio.transcriptions.create(**data)
                    transcription_chunks = response.chunks

                # Extraire le nom du fichier sans extension
                audio_filename = os.path.splitext(os.path.basename(audio_file.name))[0]
                output_file_path = f"data/{audio_filename}.txt"

                with open(output_file_path, "w") as output_file:
                    transcription_lines = []
                    for chunk in transcription_chunks:
                        line = f"[{chunk['timestamp'][0]} - {chunk['timestamp'][1]}] {chunk['text']}\n"
                        transcription_lines.append(line)
                        output_file.write(line)

                transcription_text = ''.join(transcription_lines)
                output_filename = os.path.basename(output_file_path)

    elif request.args.get('audio_file'):
        audio_filename = request.args.get('audio_file')
        output_file_path = f"data/{os.path.splitext(audio_filename)[0]}.txt"
        if os.path.exists(output_file_path):
            with open(output_file_path, "r") as output_file:
                transcription_text = output_file.read()
            output_filename = os.path.basename(output_file_path)

    return render_template('index.html', transcription_text=transcription_text, output_filename=output_filename)

@app.route('/download/<filename>', methods=['GET'])
def download(filename):
    return send_from_directory(directory='data', path=filename, as_attachment=True)

if __name__ == '__main__':
    os.makedirs('./uploads', exist_ok=True)
    os.makedirs('./data', exist_ok=True)
    app.run(debug=True)
