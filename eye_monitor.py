import cv2
import time

face_cascade = cv2.CascadeClassifier(
'haarcascade_frontalface_default.xml'
)

eye_cascade = cv2.CascadeClassifier(
'haarcascade_eye.xml'
)

cap = cv2.VideoCapture(0)

eyes_closed_start = None
ALERT_TIME = 30   # demo time

while True:

    ret, frame = cap.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:

        roi_gray = gray[y:y+h,x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray)

        if len(eyes) == 0:

            if eyes_closed_start is None:
                eyes_closed_start = time.time()

            elapsed = time.time() - eyes_closed_start

            cv2.putText(frame,"Eyes Closed",
                        (50,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,(0,0,255),2)

            if elapsed > ALERT_TIME:

                cv2.putText(frame,"ALERT!",
                            (50,100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1.5,(0,0,255),3)

        else:

            eyes_closed_start = None

            cv2.putText(frame,"Eyes Open",
                        (50,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,(0,255,0),2)

    cv2.imshow("Taxi Safety Monitor",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()