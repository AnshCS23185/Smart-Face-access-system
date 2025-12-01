from flask import Flask, request, render_template
import os
import cv2
import numpy as np

app = Flask(__name__)
UPLOAD_FOLDER = 'images'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('capture.html')

@app.route('/upload', methods=['POST'])
def upload():
    name = request.form['name']
    image_file = request.files['image']

    if image_file:
        image_path = os.path.join(UPLOAD_FOLDER, f"{name}.jpg")
        image_file.save(image_path)

        # Optional: Load and process image using OpenCV
        img = cv2.imread(image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite(image_path, gray)

        return f"Face registered for {name}!"

    return "No image uploaded."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
