#!/usr/bin/env python3
"""
Face Registration System for Security Monitoring
Allows users to register multiple people with their names, roll numbers, and reference images.
"""

import cv2
import os
import json
import numpy as np
from deepface import DeepFace
import time

class FaceRegistration:
    def __init__(self, data_dir="registered_faces"):
        self.data_dir = data_dir
        self.registered_faces_file = os.path.join(data_dir, "registered_faces.json")
        self.images_dir = os.path.join(data_dir, "images")
        
        # Create directories if they don't exist
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.images_dir, exist_ok=True)
        
        # Load existing registrations
        self.registered_faces = self.load_registered_faces()
    
    def load_registered_faces(self):
        """Load existing face registrations from JSON file."""
        if os.path.exists(self.registered_faces_file):
            try:
                with open(self.registered_faces_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_registered_faces(self):
        """Save face registrations to JSON file."""
        with open(self.registered_faces_file, 'w') as f:
            json.dump(self.registered_faces, f, indent=2)
    
    def capture_face_images(self, person_name, roll_number, num_images=5):
        """Capture multiple face images for a person."""
        print(f"\n=== Registering {person_name} (Roll: {roll_number}) ===")
        print(f"Capturing {num_images} face images...")
        print("Press 'c' to capture, 'q' to quit, 's' to skip current image")
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open camera")
            return False
        
        person_dir = os.path.join(self.images_dir, person_name)
        os.makedirs(person_dir, exist_ok=True)
        
        captured_images = []
        image_count = 0
        
        while image_count < num_images:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame")
                break
            
            # Create a copy for display
            display_frame = frame.copy()
            
            # Add instructions to frame
            cv2.putText(display_frame, f"Capturing {person_name} - Roll: {roll_number}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_frame, f"Image {image_count + 1}/{num_images}", 
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            cv2.putText(display_frame, "Press 'c' to capture, 'q' to quit, 's' to skip", 
                       (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            
            # Try to detect face
            try:
                # Use DeepFace to detect face
                face_objs = DeepFace.extract_faces(img_path=frame, enforce_detection=False)
                if face_objs:
                    # Draw rectangle around detected face
                    face_obj = face_objs[0]
                    facial_area = face_obj['facial_area']
                    x, y, w, h = facial_area['x'], facial_area['y'], facial_area['w'], facial_area['h']
                    cv2.rectangle(display_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(display_frame, "Face Detected", (x, y - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                else:
                    cv2.putText(display_frame, "No Face Detected", (10, 120), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            except:
                cv2.putText(display_frame, "No Face Detected", (10, 120), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            cv2.imshow("Face Registration", display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                print("Registration cancelled")
                break
            elif key == ord('c'):
                # Capture image
                try:
                    # Verify face is detected
                    face_objs = DeepFace.extract_faces(img_path=frame, enforce_detection=False)
                    if face_objs:
                        image_path = os.path.join(person_dir, f"{person_name}_{image_count + 1}.jpg")
                        cv2.imwrite(image_path, frame)
                        captured_images.append(image_path)
                        image_count += 1
                        print(f"Image {image_count} captured: {image_path}")
                        
                        # Show success message
                        cv2.putText(display_frame, "Image Captured!", (10, 150), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                        cv2.imshow("Face Registration", display_frame)
                        cv2.waitKey(1000)  # Show message for 1 second
                    else:
                        print("No face detected. Please position your face in the camera.")
                except Exception as e:
                    print(f"Error capturing image: {e}")
            elif key == ord('s'):
                print(f"Skipping image {image_count + 1}")
                image_count += 1
        
        cap.release()
        cv2.destroyAllWindows()
        
        if captured_images:
            # Register the person with roll number
            self.registered_faces[person_name] = {
                "roll_number": roll_number,
                "images": captured_images,
                "registered_date": time.strftime("%Y-%m-%d %H:%M:%S")
            }
            self.save_registered_faces()
            print(f"\n✅ {person_name} (Roll: {roll_number}) registered successfully with {len(captured_images)} images!")
            return True
        else:
            print(f"\n❌ No images captured for {person_name}")
            return False
    
    def list_registered_people(self):
        """List all registered people."""
        if not self.registered_faces:
            print("No people registered yet.")
            return
        
        print("\n=== Registered People ===")
        for name, data in self.registered_faces.items():
            roll_number = data.get('roll_number', 'N/A')
            print(f"👤 {name}")
            print(f"   Roll Number: {roll_number}")
            print(f"   Images: {len(data['images'])}")
            print(f"   Registered: {data['registered_date']}")
            print()
    
    def delete_person(self, person_name):
        """Delete a registered person."""
        if person_name in self.registered_faces:
            # Remove images
            person_dir = os.path.join(self.images_dir, person_name)
            if os.path.exists(person_dir):
                for file in os.listdir(person_dir):
                    os.remove(os.path.join(person_dir, file))
                os.rmdir(person_dir)
            
            # Remove from registry
            del self.registered_faces[person_name]
            self.save_registered_faces()
            print(f"✅ {person_name} deleted successfully!")
        else:
            print(f"❌ {person_name} not found in registered people.")

def main():
    """Main registration interface."""
    registration = FaceRegistration()
    
    while True:
        print("\n" + "="*50)
        print("FACE REGISTRATION SYSTEM")
        print("="*50)
        print("1. Register new person")
        print("2. List registered people")
        print("3. Delete person")
        print("4. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            name = input("Enter person's name: ").strip()
            if not name:
                print("❌ Name cannot be empty!")
                continue
                
            roll_number = input("Enter roll number: ").strip()
            if not roll_number:
                print("❌ Roll number cannot be empty!")
                continue
            
            num_images = input("Number of images to capture (default 5): ").strip()
            try:
                num_images = int(num_images) if num_images else 5
            except:
                num_images = 5
            
            registration.capture_face_images(name, roll_number, num_images)
        
        elif choice == "2":
            registration.list_registered_people()
        
        elif choice == "3":
            registration.list_registered_people()
            name = input("Enter name to delete: ").strip()
            if name:
                confirm = input(f"Are you sure you want to delete {name}? (y/n): ").strip().lower()
                if confirm == 'y':
                    registration.delete_person(name)
            else:
                print("❌ Name cannot be empty!")
        
        elif choice == "4":
            print("Goodbye!")
            break
        
        else:
            print("❌ Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main() 