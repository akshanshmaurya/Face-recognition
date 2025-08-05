import cv2
import time
import numpy as np
from ultralytics import YOLO
import os
import json
from deepface import DeepFace

class SecurityMonitoringSystem:
    def __init__(self):
        self.model = YOLO("yolov8n.pt")
        self.rtsp = 0  # Change to your camera source if needed
        self.cap = cv2.VideoCapture(self.rtsp)
        self.registered_faces = self.load_registered_faces()
        print(f"Loaded {len(self.registered_faces)} registered people: {list(self.registered_faces.keys())}")
        self.frame_count = 0
        self.last_recognition_results = []  # List of dicts: {box, label, color}

    def load_registered_faces(self):
        data_dir = "registered_faces"
        registered_faces_file = os.path.join(data_dir, "registered_faces.json")
        if os.path.exists(registered_faces_file):
            try:
                with open(registered_faces_file, 'r') as f:
                    return json.load(f)
            except:
                print("Warning: Could not load registered faces file")
                return {}
        else:
            print("No registered faces found. Please run face_registration.py first.")
            return {}

    def recognize_face(self, frame):
        if not self.registered_faces:
            return None
        try:
            # Resize for speed
            resized = cv2.resize(frame, (160, 160))
            temp_frame_path = "temp_frame.jpg"
            cv2.imwrite(temp_frame_path, resized)
            best_match = None
            best_score = 0
            for person_name, person_data in self.registered_faces.items():
                for image_path in person_data['images']:
                    try:
                        result = DeepFace.verify(
                            img1_path=temp_frame_path,
                            img2_path=image_path,
                            enforce_detection=False,
                            model_name="Facenet"
                        )
                        if result["verified"]:
                            distance = result.get("distance", 1.0)
                            if distance < best_score or best_match is None:
                                best_match = {
                                    "name": person_name,
                                    "roll_number": person_data.get("roll_number", "N/A"),
                                    "distance": distance
                                }
                                best_score = distance
                    except Exception:
                        continue
            if os.path.exists(temp_frame_path):
                os.remove(temp_frame_path)
            if best_match and best_score < 0.6:
                return best_match
        except Exception as e:
            print(f"Face recognition error: {e}")
            if os.path.exists("temp_frame.jpg"):
                os.remove("temp_frame.jpg")
        return None

    def run(self):
        print("Starting Security Monitoring System (Continuous Recognition)...")
        print("Press 'q' to quit")
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Error: Could not read frame")
                break
            detections = self.model(frame, classes=[0], verbose=False)
            persons = [d for d in detections[0].boxes.data if d[4] > 0.6]
            recognized_people = []
            new_results = []
            self.frame_count += 1
            for idx, box in enumerate(persons):
                x1, y1, x2, y2, conf, cls = box
                person_crop = frame[int(y1):int(y2), int(x1):int(x2)]
                if person_crop.size == 0:
                    continue
                # Only run recognition every 5th frame
                if self.frame_count % 5 == 0 or len(self.last_recognition_results) <= idx:
                    recognized = self.recognize_face(person_crop)
                    if recognized:
                        label = f"{recognized['name']} ({recognized['roll_number']})"
                        color = (0, 255, 0)
                    else:
                        label = "Unrecognized"
                        color = (0, 0, 255)
                    new_results.append({"box": (x1, y1, x2, y2), "label": label, "color": color})
                else:
                    # Use cached result
                    prev = self.last_recognition_results[idx]
                    label = prev["label"]
                    color = prev["color"]
                    new_results.append(prev)
                recognized_people.append(label)
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
                cv2.putText(frame, label, (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            self.last_recognition_results = new_results
            y_offset = 30
            if recognized_people:
                for i, person in enumerate(recognized_people):
                    cv2.putText(frame, f"Detected: {person}", (20, y_offset + i * 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            else:
                cv2.putText(frame, "No person detected", (20, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            resized_frame = cv2.resize(frame, (640, 480))
            cv2.imshow("Security Monitoring", resized_frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        self.cap.release()
        cv2.destroyAllWindows()

def main():
    system = SecurityMonitoringSystem()
    system.run()

if __name__ == "__main__":
    main()