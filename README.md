## PoseMaster – Real-Time AI Fitness Coach

PoseMaster is a real-time, computer vision–based AI fitness coaching system that analyzes human exercise performance from a live webcam feed. It performs pose estimation, repetition counting, real-time form evaluation, AI-generated coaching feedback, and voice guidance, making it suitable for home workouts, fitness training, and rehabilitation monitoring.
The system combines deep learning–based pose estimation with classical joint-angle analysis to deliver accurate yet interpretable feedback in real time.

## Key Highlights
Real-time pose estimation from webcam video
Automatic exercise detection and repetition counting
Continuous, real-time form evaluation (no offline or dummy data)
Biomechanical joint-angle analysis for interpretable feedback
AI-powered coaching feedback using a language model
Voice-based corrective guidance with cooldown control
Streamlit-based interactive dashboard
Modular, production-style Python project structure

## Tech Stack
Programming Language: Python
Computer Vision: OpenCV
Pose Estimation: MediaPipe (BlazePose)
Numerical Processing: NumPy
AI Feedback: Hugging Face Transformers + LangChain
Voice Feedback: Text-to-Speech (macOS compatible)
Web Interface: Streamlit
Dataset: COCO 2017 Human Keypoints

## DATASETS

This project uses the **COCO 2017 Human Keypoints Dataset** for validation and benchmarking.

- Dataset: COCO 2017 Validation Set
- Task: Human Pose / Keypoint Estimation
- Annotations: person_keypoints_val2017.json

Pose estimation is performed using MediaPipe models pretrained on COCO and MPII datasets.
COCO data is used for visualization, evaluation, and dataset credibility.

Citation:
Lin et al., "Microsoft COCO: Common Objects in Context", ECCV 2014.

## MODELS
This directory is reserved for custom-trained or exported models. 
Currently, the project uses pretrained models from MediaPipe and Hugging Face,
which are loaded directly from their respective libraries.

## Setup
```bash
conda create -n pose python=3.10
conda activate pose
pip install -r requirements.txt
python -m src.main
streamlit run streamlit_app.py
