import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import pygame
import winsound
import time
import threading
import math

# -------- ALARM SETUP --------
pygame.mixer.init()
# Create a beep sound using pygame
sample_rate = 44100
duration = 0.5
frequency = 1000
samples = int(sample_rate * duration)
buffer = bytearray()
for i in range(samples):
    sample = int(127 + 127 * math.sin(2 * math.pi * frequency * i / sample_rate))
    buffer.append(sample)
beep_sound = pygame.mixer.Sound(buffer=buffer)

alarm_thread = None
alarm_active = False

def beep_loop():
    while alarm_active:
        beep_sound.play()
        time.sleep(0.5)  # Play beep every 0.5 seconds

def start_alarm():
    global alarm_thread, alarm_active
    if not alarm_active:
        alarm_active = True
        print("Alarm started")  # Debug print
        alarm_thread = threading.Thread(target=beep_loop)
        alarm_thread.start()

def stop_alarm():
    global alarm_thread, alarm_active
    alarm_active = False
    print("Alarm stopped")  # Debug print
    if alarm_thread and alarm_thread.is_alive():
        alarm_thread.join()

# -------- MEDIAPIPE --------
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

model_path = 'face_landmarker.task'

BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=mp.tasks.vision.RunningMode.VIDEO,
    num_faces=1,
    min_face_detection_confidence=0.5,
    min_face_presence_confidence=0.5,
    min_tracking_confidence=0.5,
    output_face_blendshapes=False,
    output_facial_transformation_matrixes=False
)

with FaceLandmarker.create_from_options(options) as landmarker:
    cap = cv2.VideoCapture(0)

    THRESHOLD = 0.15
    # FRAMES = 75  # Removed for immediate alarm

    # counter = 0  # Removed
    alarm_on = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp_ms = int(cap.get(cv2.CAP_PROP_POS_MSEC))

        result = landmarker.detect_for_video(mp_image, timestamp_ms)

        if result.face_landmarks:
            face = result.face_landmarks[0]
            h, w, _ = frame.shape

            left_eye = np.array([[face[i].x * w, face[i].y * h] for i in LEFT_EYE])
            right_eye = np.array([[face[i].x * w, face[i].y * h] for i in RIGHT_EYE])

            ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2

            cv2.putText(frame, f"EYE: {ear:.2f}", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

            if ear < THRESHOLD:
                alarm_on = True
            else:
                alarm_on = False

        # 🔊 ALARM CONTROL
        if alarm_on:
            start_alarm()
            cv2.putText(frame, "WAKE UP !!!", (100, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0,0,255), 5)
        else:
            stop_alarm()

        cv2.imshow("Drowsiness Alert System", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    stop_alarm()
    cap.release()
    cv2.destroyAllWindows()