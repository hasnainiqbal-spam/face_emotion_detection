Face Emotion Detection

A real-time facial emotion detection system built with Python and OpenCV that identifies human emotions through a webcam feed.

## Features

-  Real-time emotion detection via webcam
-  Detects **7 emotions**: Happy, Sad, Angry, Surprised, Fear, Disgust, Neutral
-  Fast and lightweight — runs locally on your machine
-  Simple to set up and run

---

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access & face detection |

## 📁 Project Structure

```
face_emotion_detection/
│
├── main.py                 # Entry point — run this to start
├── requirements.txt        # All dependencies
├── README.md               # You are here
└── ...                     # Other project files
```

---

##  Installation & Setup

Follow these steps to run the project on your own machine.

### 1. Clone the repository

```bash
git clone https://github.com/hasnainiqbal-spam/face_emotion_detection.git
cd face_emotion_detection
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

Your webcam will open and start detecting emotions in real time. Press `Q` to quit.

---

##  Detected Emotions

| Emotion | Description |
|---|---|
|  Happy | Smiling or joyful expression |
|  Sad | Downcast or sorrowful expression |
|  Angry | Frowning or tense expression |
|  Surprised | Wide eyes or open mouth |
|  Fear | Fearful or anxious expression |
|  Disgust | Disgusted or revolted expression |
|  Neutral | Calm, no strong emotion |

---

##  Requirements

- Python 3.7+
- A working webcam
- Windows / Mac / Linux

---

##  Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

##  Author

**Hasnain Iqbal**
- GitHub: [@hasnainiqbal-spam](https://github.com/hasnainiqbal-spam)

---

##  License

This project is open source and available under the [MIT License](LICENSE).
