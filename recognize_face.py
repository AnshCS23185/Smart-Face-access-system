import face_recognition
import cv2
import pymongo
import numpy as np
import pywhatkit as kit
from google_sheet_utils import get_task, log_login
import serial
from datetime import datetime
from urllib.parse import quote_plus
import time

# Encode password safely
username = "smartfaceuser"
password = quote_plus("Smart123!@#")

# MongoDB connection
uri = f"mongodb+srv://{username}:{password}@iot.tuglxps.mongodb.net/?retryWrites=true&w=majority&appName=IOT"
client = pymongo.MongoClient(uri)
db = client["smartface"]
collection = db["users"]

# Load face encodings
known_encodings = []
known_names = []
for user in collection.find():
    known_encodings.append(np.array(user['encoding']))
    known_names.append(user['name'])

# NodeMCU Serial
ser = serial.Serial('COM9', 9600)  # Change COM if needed

# Webcam
cam = cv2.VideoCapture("http://100.93.9.82:4747/video")
print("📲 Starting face recognition... Press Q to quit.")

# Track recognized names
recognized_names = set()

while True:
    ret, frame = cam.read()
    if not ret:
        print("❌ Webcam not found.")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    faces = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, faces)

    for enc in encodings:
        matches = face_recognition.compare_faces(known_encodings, enc)
        name = "Unknown"

        if True in matches:
            index = matches.index(True)
            name = known_names[index]

            if name in recognized_names:
                print(f"⚠️ Already recognized: {name} — skipping.")
                continue

            recognized_names.add(name)
            print(f"✅ Face matched: {name}")

            task = get_task(name)
            if task:
                now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                msg = f"Hello {name}, Task: {task.get('Task', '-')}, Room: {task.get('Room', '-')}"
                phone = f"+91{task.get('Phone Number', '')}"
                print(f"📲 Sending WhatsApp to {phone}: {msg}")

                try:
                    kit.sendwhatmsg_instantly(phone, msg, wait_time=20, tab_close=False, close_time=60)
                except Exception as e:
                    print(f"❌ WhatsApp failed: {e}")

                log_login(name, task.get('Emp ID', 'Unknown'))
                print("📊 Logged to Google Sheet.")

                nodemcu_msg = f"ACCESS_GRANTED:{name}:{now}"
                ser.write((nodemcu_msg + "\n").encode())
                print(f"🧠 Sent to NodeMCU: {nodemcu_msg}")

        else:
            print("🔒 Unknown face.")
            ser.write(b"ACCESS_DENIED\n")
            print("🧠 Sent ACCESS_DENIED to NodeMCU")

    # Show video
    # Show video
    cv2.imshow("Face Recognition", frame)
    key = cv2.waitKey(10)  # Wait slightly longer to catch input
    if key == ord('q'):
        print("🛑 Quit command received.")
        break


# Cleanup
cam.release()
ser.close()
cv2.destroyAllWindows()
