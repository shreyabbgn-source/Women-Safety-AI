import cv2
from deepface import DeepFace

def run_emotion_detection():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera not found")
        return

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        try:
            result = DeepFace.analyze(
                frame,
                actions=['emotion'],
                enforce_detection=False
            )

            emotion = result[0]['dominant_emotion']

            color = (0,255,0)

            if emotion in ['fear','angry','sad']:
                text = "ALERT!"
                color = (0,0,255)
            else:
                text = emotion

            cv2.putText(frame, text, (50,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, color, 2)

        except:
            pass

        cv2.imshow("Women Safety AI Surveillance", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()