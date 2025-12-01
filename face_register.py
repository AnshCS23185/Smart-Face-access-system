import face_recognition # type: ignore
import os
import pymongo
from urllib.parse import quote_plus
from google_sheet_utils import get_task
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
username = "smartfaceuser"
password = quote_plus("Smart123!@#")  # Automatically encodes special characters

uri = f"mongodb+srv://{username}:{password}@iot.tuglxps.mongodb.net/?retryWrites=true&w=majority&appName=IOT"

client = pymongo.MongoClient(uri)
db = client["smartface"]
collection = db["users"]

path = 'images'

for file in os.listdir(path):
    if file.endswith('.jpg'):
        name = os.path.splitext(file)[0]
        img = face_recognition.load_image_file(f"{path}/{file}")
        enc = face_recognition.face_encodings(img)[0]
        collection.insert_one({"name": name, "encoding": enc.tolist()})

@app.route('/get-task/<name>')
def get_task(name):
    task = fetch_task_for(name)
    if task:
        return jsonify(task)
    else:
        return jsonify({"error": "No task found"}), 404
