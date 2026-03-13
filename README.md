# 🚨 Women Safety AI App

An AI-powered safety monitoring application designed to enhance personal security using computer vision, speech recognition, and real-time location services.

---

## 📌 Features

### 🤖 AI Emotion Detection
Detects distress emotions (fear, anger, sadness) using DeepFace and automatically triggers safety alerts.

### 🚨 Emergency SOS
Allows users to send emergency alerts with their live location.

### 🎙 Voice Activated SOS
Users can activate SOS by saying keywords like **"help"**, **"sos"**, or **"emergency"**.

### 👨‍👩‍👧 Trusted Contacts
Users can save trusted contacts and quickly share their location during emergencies.

### 📍 Nearby Police Stations
Find nearby police stations using OpenStreetMap APIs.

### 🗺 Safe Route Finder
Provides safe navigation routes using the OSRM routing API.

### ⏱ Safety Timer
Triggers emergency alerts if the user does not confirm safety within a set time.

### 📹 Evidence Recording
Automatically records video evidence when an emergency is detected.

### 🔊 Emergency Alarm
Triggers a loud alarm to attract attention during emergencies.

---

## 🛠 Tech Stack

- **Python**
- **Streamlit**
- **OpenCV**
- **DeepFace**
- **Vosk (Speech Recognition)**
- **OpenStreetMap APIs**
- **OSRM Routing API**

---

## 📂 Project Structure


Women-Safety-AI
│
├── app.py
├── emotion_detection.py
├── emotion_labels.py
├── emotion_model.hdf5
├── eye_monitor.py
├── haarcascade_eye.xml
├── haarcascade_frontalface_default.xml
├── requirements.txt
└── README.md


---

## ⚙️ Installation

Clone the repository:


git clone https://github.com/YOUR_USERNAME/Women-Safety-AI.git

cd Women-Safety-AI


Install dependencies:


pip install -r requirements.txt


Run the application:


streamlit run app.py


---

## 🚀 Future Improvements

- Danger zone detection
- Real-time safety heatmaps
- SMS based SOS alerts
- Mobile deployment

---

## 👩‍💻 Author

Shreya Gupta