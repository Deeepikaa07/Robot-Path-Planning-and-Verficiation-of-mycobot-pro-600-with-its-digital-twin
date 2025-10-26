# 🤖 Connecting MyCobot Pro 600 with Its Digital Twin

This project demonstrates how to **connect the MyCobot Pro 600** robotic arm with its **digital twin** to perform path planning, simulation, and real-world motion execution.  
The setup allows verification of robot movements in a virtual environment before physically executing them.

---

## 🧩 Overview

This repository contains:
- Digital twin configuration files  
- Python scripts for **TCP/IP socket communication**  
- MATLAB/ROS integration scripts for motion simulation  
- Setup instructions and project documentation  

---

## 🧠 Prerequisites

Before you begin, make sure you have:

- ✅ Completed the setup from previous labs (robot calibration, software installations)
- ✅ Access to the **MyCobot Pro 600**
- ✅ A computer with the required software

### 💻 Software Requirements

| Software | Purpose | Reference |
|-----------|----------|------------|
| **MATLAB** | Digital twin simulation | [Get MATLAB for ASU students](https://asu.service-now.com) |
| **ROS** | Robot Operating System integration | [ROS Tutorials](https://wiki.ros.org/ROS/Tutorials) |
| **Python** | Socket programming | [Python Sockets Guide](https://realpython.com/python-sockets/) |
| **OpenCV** | arUco marker detection | [OpenCV arUco Docs](https://docs.opencv.org/master/d5/dae/tutorial_aruco_detection.html) |
| **Blender** | 3D modeling (optional) | [Learn Blender](https://www.blender.org/support/tutorials/) |

---

## ⚙️ Project Tasks

### 1️⃣ Robot Kinematics
- Define and verify the **homogeneous transformations** for all joints of the MyCobot Pro 600.

### 2️⃣ Digital Twin Creation
- Build a **digital twin** in MATLAB, ROS, or Blender.
- Ensure the digital twin accurately reflects the physical robot.

### 3️⃣ Socket Programming & Communication
Connect the robot to your computer and send movement commands through **Python sockets** or **MATLAB TCP/IP**.

Example setup steps:

```bash
# Connect robot and enable TCP Server
Go to: Tools → Configuration → Network/Serial Port → Start TCP Server

# Bring robot to home position
Return to Home

# Run Python control script
python robot_control.py
```

Example snippet (Python):
```python
import socket

HOST = "192.168.1.10"  # Robot IP
PORT = 9000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
s.sendall(b"MOVJ 0 0 0 0 0 0\n")
s.close()
```

---

### 4️⃣ Camera and Marker Setup
- Connect the **AI Kit camera** to your computer.  
- Place two **arUco markers** within the robot workspace.

```python
# Example: Detect arUco markers using OpenCV
import cv2
import cv2.aruco as aruco

frame = cv2.imread('markers.jpg')
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
dictionary = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
corners, ids, _ = aruco.detectMarkers(gray, dictionary)
aruco.drawDetectedMarkers(frame, corners, ids)
cv2.imshow('Detected Markers', frame)
```

---

### 5️⃣ Path Planning and Execution
- Plan a **linear motion path** between the two markers in the digital twin.  
- Verify kinematics and execute the path on the real robot.

---

## 📦 Deliverables

Include the following in your GitHub repository:
- 📝 **Detailed report** with all relevant kinematic equations  
- 💻 **Program files** (Python, MATLAB, etc.)  
- 🎥 **Video demonstration** of the robot executing the motion  

---
