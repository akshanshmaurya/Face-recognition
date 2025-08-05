# 🔐 Security Monitoring System

A Python-based security monitoring system that uses computer vision to detect and recognize authorized persons in a room. The system can register multiple people with their names, roll numbers, and recognize them in real-time.

## ✨ Features

- **👥 Multi-Person Registration**: Register unlimited people with their names and roll numbers
- **🔍 Real-time Face Recognition**: Uses DeepFace for accurate face recognition
- **📋 Roll Number Display**: Shows roll numbers along with names during recognition
- **🚨 Smart Alarm System**: Triggers alarms for unauthorized access
- **⏱️ Timer Management**: Monitors time limits for second person entry
- **📹 Live Video Monitoring**: Real-time video feed with bounding boxes and status
- **👤 Name & Roll Display**: Shows recognized person names and roll numbers on screen
- **🔄 Easy Management**: Add, remove, and manage registered people

## 🛠️ Prerequisites

- Python 3.8 or higher
- Webcam or IP camera
- Windows 10/11 (tested on Windows)
- Good lighting for face recognition

## 🚀 Quick Start

### 1. Setup Environment
```bash
# Navigate to your project directory
cd your-project-folder

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Setup Wizard
```bash
# Run the interactive setup
python setup.py
```

This will:
- ✅ Check all dependencies
- 📷 Test camera access
- 👤 Guide you through registering your first person with roll number

### 3. Register People
```bash
# Register yourself and others
python face_registration.py
```

**Registration Process:**
1. Enter the person's name (e.g., "Akshansh")
2. Enter the roll number (e.g., "2023001")
3. Choose number of images (recommended: 5)
4. Position face in camera and press 'c' to capture
5. Repeat for different angles/expressions
6. System saves images and creates recognition profile

### 4. Start Monitoring
```bash
# Start the security monitoring system
python app.py
```

## 📋 System Components

### `setup.py` - Initial Setup
- Checks dependencies and camera
- Guides through first user registration with roll number
- Interactive setup wizard

### `face_registration.py` - Person Management
- Register new people with names, roll numbers, and multiple face images
- List all registered people with their roll numbers
- Delete people from the system
- Interactive camera-based registration

### `app.py` - Main Monitoring System
- Real-time person detection using YOLO
- Face recognition using DeepFace
- Displays names and roll numbers during recognition
- Alarm system for unauthorized access
- Timer management for second person
- Live video display with status information

### `test_setup.py` - System Testing
- Tests all components
- Verifies camera and dependencies
- Ensures everything is working

## 🎯 How It Works

1. **Person Detection**: YOLO continuously detects persons in the video feed
2. **Face Recognition**: When a person is detected, DeepFace compares their face with all registered images
3. **Name & Roll Recognition**: If a match is found, the person's name and roll number are displayed
4. **Verification**: Recognized people are marked as authorized
5. **Timer**: A timer starts when the first person is verified, waiting for the second person
6. **Alarm**: If unauthorized persons are detected or the timer expires, an alarm is triggered

## 📊 System States

- **🟢 Empty Room**: No persons detected, system is in standby
- **🟡 Person Detected**: Person found, starting face recognition process
- **🟢 Person Verified**: Authorized person recognized and name/roll displayed
- **⏱️ Timer Running**: Waiting for second person to enter
- **🔴 Alarm Triggered**: Unauthorized person or timer expired

## 🎮 Controls

### During Registration:
- **'c'** - Capture current image
- **'s'** - Skip current image
- **'q'** - Quit registration

### During Monitoring:
- **'q'** - Quit the application

## ⚙️ Configuration

### Camera Settings
In `app.py`, you can configure the camera source:
```python
# For webcam (default)
self.rtsp = 0

# For IP camera
self.rtsp = "rtsp://username:password@ip-address:port/stream"
```

### System Parameters
You can adjust these parameters in `app.py`:
```python
self.cooldown_time = 5                    # Time to wait before resetting
self.face_buffer_duration = 5             # Time before starting face recognition
self.face_warning_duration = 2            # Warning time before alarm
self.max_wait_time_second_person = 30     # Max time to wait for second person
```

## 📁 File Structure

```
project/
├── app.py                    # Main monitoring system
├── face_registration.py      # Person registration system
├── setup.py                  # Setup wizard
├── test_setup.py            # System testing
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── registered_faces/        # Registered people data
│   ├── registered_faces.json
│   └── images/
│       ├── Akshansh/
│       │   ├── Akshansh_1.jpg
│       │   ├── Akshansh_2.jpg
│       │   └── ...
│       └── OtherPerson/
│           └── ...
└── venv/                    # Virtual environment
```

## 🔧 Troubleshooting

### Common Issues

1. **Camera Not Working**
   - Check if camera is connected and not in use
   - Try different camera index (0, 1, 2, etc.)
   - Close other applications using the camera

2. **Face Recognition Not Working**
   - Ensure good lighting conditions
   - Use clear, front-facing photos during registration
   - Try registering with more images (5-10)
   - Check that face is clearly visible in camera

3. **Import Errors**
   - Make sure virtual environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`
   - Run: `python test_setup.py` to verify installation

4. **Performance Issues**
   - Reduce video resolution in the code
   - Close other applications
   - Use a more powerful computer

### Getting Help

If you encounter issues:

1. Run the test script: `python test_setup.py`
2. Check the console output for error messages
3. Verify all dependencies are installed correctly
4. Ensure camera is working and accessible

## 📦 Dependencies

- `opencv-python` - Computer vision and video processing
- `numpy` - Numerical operations
- `ultralytics` - YOLO object detection
- `deepface` - Face recognition
- `tf-keras` - TensorFlow Keras compatibility

## 🎯 Example Usage

### Registering Yourself (Akshansh):
```bash
python face_registration.py
# Choose option 1: Register new person
# Enter name: Akshansh
# Enter roll number: 2023001
# Capture 5 images from different angles
```

### Registering Another Person:
```bash
python face_registration.py
# Choose option 1: Register new person
# Enter name: John
# Enter roll number: 2023002
# Capture 5 images
```

### Starting Monitoring:
```bash
python app.py
# System will recognize "Akshansh (Roll: 2023001)" and "John (Roll: 2023002)"
# Display their names and roll numbers on screen
# Trigger alarm for unrecognized people
```

## 📄 License

This project is for educational and personal use. Please ensure you have permission to monitor any areas or persons.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

---

**🎉 Ready to start? Run `python setup.py` to begin!** 