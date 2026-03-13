import streamlit as st
from emotion_detection import run_emotion_detection
import requests
from streamlit_geolocation import streamlit_geolocation
import time
import winsound
import vosk
import sounddevice as sd
import json
import cv2
import datetime
import folium
from streamlit_folium import st_folium


# -----------------------------
# TRUSTED CONTACTS STORAGE
# -----------------------------
if "contacts" not in st.session_state:
    st.session_state.contacts = []


# -----------------------------
# RECORD EVIDENCE FUNCTION
# -----------------------------
def record_evidence():

    cap = cv2.VideoCapture(0)

    fourcc = cv2.VideoWriter_fourcc(*'XVID')

    filename = f"evidence_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"

    out = cv2.VideoWriter(filename, fourcc, 20.0, (640, 480))

    start_time = datetime.datetime.now()

    st.warning("📹 Recording evidence...")

    while (datetime.datetime.now() - start_time).seconds < 15:

        ret, frame = cap.read()

        if not ret:
            break

        out.write(frame)

        cv2.imshow("Recording Evidence", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

    st.success(f"Evidence saved as {filename}")


# -----------------------------
# APP TITLE
# -----------------------------
st.title("🚨 Women Safety AI App")


# -----------------------------
# FEATURE SELECTOR
# -----------------------------
mode = st.selectbox(
    "Select Feature",
    [
        "Emotion Detection",
        "Safe Route",
        "Nearby Police",
        "Trusted Contacts",
        "Emergency SOS",
        "Safety Timer",
        "Emergency Alarm",
        "Voice Activated SOS"
    ]
)


# -----------------------------
# EMOTION DETECTION
# -----------------------------
if mode == "Emotion Detection":

    st.header("AI Emotion Detection")

    if st.button("Start Emotion Detection"):

        emotion = run_emotion_detection()

        if emotion in ["fear", "angry", "sad"]:

            st.error("🚨 Distress Detected!")

            record_evidence()

            location = streamlit_geolocation()

            if location:

                lat = location["latitude"]
                lon = location["longitude"]

                maps_link = f"https://maps.google.com/?q={lat},{lon}"

                st.write("Auto SOS triggered:")
                st.write(maps_link)


# -----------------------------
# SAFE ROUTE
# -----------------------------
elif mode == "Safe Route":

    st.header("Safe Route Finder")

    location = streamlit_geolocation()

    if location:

        start_lat = location["latitude"]
        start_lon = location["longitude"]

        st.success(f"Current Location: {start_lat}, {start_lon}")

        end_lat = st.text_input("Destination Latitude")
        end_lon = st.text_input("Destination Longitude")

        if st.button("Find Safe Route"):

            try:

                url = f"http://router.project-osrm.org/route/v1/driving/{start_lon},{start_lat};{end_lon},{end_lat}?overview=false"

                response = requests.get(url, timeout=20)

                data = response.json()

                distance = data["routes"][0]["distance"] / 1000
                duration = data["routes"][0]["duration"] / 60

                st.success(f"Distance: {distance:.2f} km")
                st.success(f"Estimated Time: {duration:.2f} minutes")

                maps_link = f"https://www.google.com/maps/dir/{start_lat},{start_lon}/{end_lat},{end_lon}"

                st.write("🗺 Open route in Google Maps:")
                st.write(maps_link)

            except:

                st.error("Route service unavailable.")


# -----------------------------
# NEARBY POLICE
# -----------------------------
elif mode == "Nearby Police":

    st.header("Find Nearby Police Stations")

    location = streamlit_geolocation()

    if location:

        lat = location["latitude"]
        lon = location["longitude"]

        st.success(f"Detected Location: {lat}, {lon}")

        query = f"""
        [out:json];
        node["amenity"="police"](around:5000,{lat},{lon});
        out;
        """

        url = "https://overpass-api.de/api/interpreter"

        try:

            response = requests.post(url, data=query, timeout=20)

            if response.status_code != 200:
                st.error("Overpass API error")

            else:

                data = response.json()

                st.subheader("Nearby Police Stations")

                if len(data["elements"]) == 0:
                    st.warning("No police stations found nearby.")

                for place in data["elements"][:5]:

                    name = place.get("tags", {}).get("name", "Unknown Police Station")

                    p_lat = place["lat"]
                    p_lon = place["lon"]

                    maps_link = f"https://maps.google.com/?q={p_lat},{p_lon}"

                    st.write(f"🚓 {name} — [Open Map]({maps_link})")

        except:

            st.error("Unable to fetch police stations from OpenStreetMap.")


# -----------------------------
# TRUSTED CONTACTS
# -----------------------------
elif mode == "Trusted Contacts":

    st.header("👨‍👩‍👧 Trusted Contacts")

    name = st.text_input("Contact Name")
    phone = st.text_input("Phone Number")

    if st.button("Add Contact"):

        if name and phone:

            st.session_state.contacts.append({
                "name": name,
                "phone": phone
            })

            st.success("Contact Added")

    st.subheader("Saved Contacts")

    for c in st.session_state.contacts:

        st.write(f"{c['name']} — {c['phone']}")


# -----------------------------
# EMERGENCY SOS
# -----------------------------
elif mode == "Emergency SOS":

    st.header("Emergency SOS")

    location = streamlit_geolocation()

    if location:

        lat = location["latitude"]
        lon = location["longitude"]

        st.success(f"Detected Location: {lat}, {lon}")

        if st.button("Send SOS"):

            maps_link = f"https://maps.google.com/?q={lat},{lon}"

            st.error("🚨 EMERGENCY ALERT!")

            st.write("Share this location with trusted contacts:")
            st.write(maps_link)

            whatsapp_link = f"https://wa.me/?text=🚨Emergency! My location: {maps_link}"

            st.write("Send via WhatsApp:")
            st.write(whatsapp_link)

            if len(st.session_state.contacts) > 0:

                st.subheader("Send to Trusted Contacts")

                for c in st.session_state.contacts:

                    link = f"https://wa.me/{c['phone']}?text=🚨Emergency! My location: {maps_link}"

                    st.write(f"{c['name']} → {link}")


# -----------------------------
# SAFETY TIMER
# -----------------------------
elif mode == "Safety Timer":

    st.header("Safety Check Timer")

    minutes = st.number_input("Set safety timer (minutes)", 1, 120)

    if st.button("Start Timer"):

        st.warning("Safety timer started")

        time.sleep(minutes * 60)

        st.error("No safety confirmation received!")

        location = streamlit_geolocation()

        if location:

            lat = location["latitude"]
            lon = location["longitude"]

            maps_link = f"https://maps.google.com/?q={lat},{lon}"

            st.write("Auto SOS triggered:")
            st.write(maps_link)


# -----------------------------
# EMERGENCY ALARM
# -----------------------------
elif mode == "Emergency Alarm":

    st.header("Emergency Alarm")

    if st.button("Activate Alarm"):

        st.error("🚨 Alarm Activated!")

        for i in range(5):
            winsound.Beep(2000, 700)


# -----------------------------
# VOICE ACTIVATED SOS
# -----------------------------
elif mode == "Voice Activated SOS":

    st.header("🎙 Voice Activated SOS")

    if st.button("Start Listening"):

        model = vosk.Model("vosk-model-small-en-us-0.15")
        samplerate = 16000

        st.info("Listening for 'help', 'sos', or 'emergency'...")

        trigger_words = ["help", "sos", "emergency", "save me"]

        with sd.RawInputStream(
            samplerate=samplerate,
            blocksize=4000,
            dtype="int16",
            channels=1
        ) as stream:

            recognizer = vosk.KaldiRecognizer(model, samplerate)

            for i in range(100):

                data, _ = stream.read(2000)

                if recognizer.AcceptWaveform(bytes(data)):

                    result = json.loads(recognizer.Result())

                    text = result.get("text", "").lower()

                    if text:
                        st.write("Recognized:", text)

                    if any(word in text for word in trigger_words):

                        st.error("🚨 Voice SOS Activated!")

                        record_evidence()

                        location = streamlit_geolocation()

                        if location:

                            lat = location["latitude"]
                            lon = location["longitude"]

                            maps_link = f"https://maps.google.com/?q={lat},{lon}"

                            st.write("Emergency Location:")
                            st.write(maps_link)

                        break