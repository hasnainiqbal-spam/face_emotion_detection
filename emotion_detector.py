import cv2
import numpy as np

def main():
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    if face_cascade.empty():
        print("Error: Could not load Haar cascade models.")
        return
    try:
        emotion_net = cv2.dnn.readNetFromONNX('emotion-ferplus-8.onnx')
    except Exception as e:
        print(f"Error loading ONNX model. Make sure emotion-ferplus-8.onnx is downloaded. {e}")
        return
    emotions = ['Neutral', 'Happy', 'Surprise', 'Sad', 'Angry', 'Disgust', 'Fear', 'Contempt']

    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps == 0.0 or fps < 1.0:
        fps = 20.0 
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter('emotion_recording.mp4', fourcc, fps, (frame_width, frame_height))

    print("Starting face emotion detection. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            roi_gray = gray[y:y+h, x:x+w]
            
            try:
                roi_resized = cv2.resize(roi_gray, (64, 64))
                blob = cv2.dnn.blobFromImage(roi_resized, 1.0, (64, 64), (0, 0, 0), swapRB=False, crop=False)
                emotion_net.setInput(blob)
                preds = emotion_net.forward()
                pred_index = np.argmax(preds[0])
                emotion_name = emotions[pred_index]
            except Exception as e:
                emotion_name = "Unknown"
            cv2.putText(frame, emotion_name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        out.write(frame)
        cv2.imshow('Face Emotion Detection', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print("Recording saved as emotion_recording.mp4")

if __name__ == "__main__":
    main()
