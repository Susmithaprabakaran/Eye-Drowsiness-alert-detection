👁️ Eye Drowsiness Detection System (Software Project)
📌 Project Overview

The Eye Drowsiness Detection System is a software-based application that detects human eye activity in real time using computer vision techniques. The system analyzes eye blinking and eye closure duration from live video captured through a webcam. If prolonged eye closure is detected, the system identifies drowsiness and triggers an alert.

This project focuses purely on software implementation without using any external hardware devices.

🎯 Objectives

To detect human eyes using a webcam

To analyze eye blinking and closure duration

To identify drowsiness using image processing techniques

To generate real-time alerts

To improve safety in fatigue-related scenarios

🛠️ Technologies Used Programming Language

Python

Libraries & Frameworks

OpenCV

MediaPipe

NumPy

Development Tools

VS Code / PyCharm

Webcam (system camera)

🔄 System Workflow

Capture real-time video using a webcam

Detect face from video frames

Detect eyes from the face region

Analyze eye state (open or closed)

Measure eye closure duration

Detect drowsiness based on threshold

Trigger alert if drowsiness is detected

📊 Flow Chart

Webcam
  ↓
Video Capture
  ↓
Face Detection
  ↓
Eye Detection
  ↓
Eye State Analysis
  ↓
Drowsiness Detection
  ↓
Alert Generation

🚨 Features

Real-time eye detection

Accurate blink detection

Drowsiness identification

Software-based alert system

Lightweight and efficient

🧠 Applications

Driver monitoring systems

Online exam monitoring

Employee fatigue detection

Health and safety systems

📂 Project Structure
 
Eye-Drowsiness-Detection/
│
├── main.py
├── utils.py
├── requirements.txt
├── README.md
└── assets/


▶️ How to Run the Project

Install Python (3.8 or above)

Install required libraries:

pip install -r requirements.txt


Run the application:

python main.py


Allow camera access

🔮 Future Enhancements

Add deep learning models for better accuracy

GUI-based interface

Cloud-based report generation

Multi-face detection
