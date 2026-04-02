
import cv2
import mediapipe as mp
import streamlit as st

def start_eye_tracking():

    mp_face_mesh = mp.solutions.face_mesh
    face_mesh = mp_face_mesh.FaceMesh()

    mp_drawing = mp.solutions.drawing_utils

    cap = cv2.VideoCapture(0)

    frame_placeholder = st.empty()

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            st.write("Camera error")
            break

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = face_mesh.process(rgb)

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    face_landmarks,
                    mp_face_mesh.FACEMESH_TESSELATION
                )

        frame_placeholder.image(frame, channels="BGR")

    cap.release()