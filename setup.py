#!/usr/bin/env python3
"""
Setup script for Security Monitoring System
Guides users through the initial setup process.
"""

import os
import sys

def print_banner():
    """Print welcome banner."""
    print("=" * 60)
    print("🔐 SECURITY MONITORING SYSTEM SETUP")
    print("=" * 60)
    print("Welcome! This script will help you set up the security monitoring system.")
    print()

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("📦 Checking dependencies...")
    
    required_packages = [
        'cv2',
        'numpy', 
        'ultralytics',
        'deepface',
        'tf_keras'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'cv2':
                import cv2
            elif package == 'tf_keras':
                import tf_keras
            else:
                __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please run: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies are installed!")
    return True

def check_camera():
    """Check if camera is accessible."""
    print("\n📷 Checking camera access...")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✅ Camera is working!")
                print(f"   Resolution: {frame.shape[1]}x{frame.shape[0]}")
                cap.release()
                return True
            else:
                print("❌ Camera opened but couldn't read frame")
                cap.release()
                return False
        else:
            print("❌ Could not open camera")
            return False
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False

def register_first_user():
    """Guide user to register the first person."""
    print("\n👤 REGISTERING FIRST USER")
    print("=" * 40)
    
    name = input("Enter your name (e.g., Akshansh): ").strip()
    if not name:
        print("❌ Name cannot be empty!")
        return False
    
    roll_number = input("Enter your roll number: ").strip()
    if not roll_number:
        print("❌ Roll number cannot be empty!")
        return False
    
    print(f"\nNow we'll register {name} (Roll: {roll_number}) with face images.")
    print("This will open the camera to capture 5 face images.")
    print("Make sure you have good lighting and your face is clearly visible.")
    
    input("\nPress Enter to start registration...")
    
    try:
        from face_registration import FaceRegistration
        registration = FaceRegistration()
        success = registration.capture_face_images(name, roll_number, 5)
        
        if success:
            print(f"\n🎉 {name} (Roll: {roll_number}) registered successfully!")
            return True
        else:
            print(f"\n❌ Failed to register {name}")
            return False
    except Exception as e:
        print(f"❌ Registration failed: {e}")
        return False

def main():
    """Main setup function."""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first.")
        return
    
    # Check camera
    if not check_camera():
        print("\n❌ Camera is not working. Please check your camera connection.")
        return
    
    print("\n✅ System is ready for setup!")
    
    # Ask if user wants to register people
    print("\n" + "=" * 40)
    print("NEXT STEPS")
    print("=" * 40)
    print("1. Register yourself and other authorized people")
    print("2. Run the security monitoring system")
    print()
    
    choice = input("Would you like to register people now? (y/n): ").strip().lower()
    
    if choice == 'y':
        print("\nLet's start with registering you first...")
        if register_first_user():
            print("\n✅ Great! You can now register additional people or start monitoring.")
            print("\nTo register more people, run: python face_registration.py")
            print("To start monitoring, run: python app.py")
        else:
            print("\n❌ Registration failed. Please try again.")
    else:
        print("\nNo problem! You can register people later by running:")
        print("python face_registration.py")
    
    print("\n" + "=" * 60)
    print("🎯 SETUP COMPLETE!")
    print("=" * 60)
    print("Commands you can use:")
    print("• python face_registration.py - Register/manage people")
    print("• python app.py - Start security monitoring")
    print("• python test_setup.py - Test system components")
    print("=" * 60)

if __name__ == "__main__":
    main() 