Connecting MyCobot Pro 600 with Its Digital Twin

This project demonstrates the process of connecting the MyCobot Pro 600 robotic arm with its digital twin for robot path planning, verification, and real-world execution. The goal is to build a synchronized environment where both the physical and virtual robots can operate in coordination.

Overview

The project involves creating a digital twin of the MyCobot Pro 600 in a simulation environment and establishing TCP/IP communication between the robot and the computer. The robot is programmed using Python socket programming to execute motion paths that are first verified within the digital twin.

Prerequisites

Before running this project, ensure you have:

Completed all required setup and preliminary configurations from previous labs (e.g., calibration, environment setup).

Installed the necessary software and verified compatibility with your system.

Access to a MyCobot Pro 600 and required peripherals (AI Kit camera, Ethernet connection, etc.).

Software Requirements

MATLAB – for digital twin modeling and communication.
Get MATLAB for ASU students

ROS (Robot Operating System) – for robot communication and simulation.
Learn ROS here

Blender – for 3D modeling and visualization.
Learn Blender here

Python – for socket programming and command execution.
Learn Python socket programming

OpenCV – for working with arUco markers.
OpenCV arUco documentation

Tasks
1. Robot Kinematics

Define and verify the homogeneous transformations for the MyCobot Pro 600.

2. Digital Twin Creation

Develop a digital twin of the robot using MATLAB, ROS, or another 3D simulation platform.

Ensure the digital twin mirrors the physical robot configuration.

3. Robot Programming via Socket Communication

Connect the robot to your computer through Ethernet.

Use Python (or MATLAB) to send and execute robot motion commands.

Example steps include:

Booting into RoboFlow OS on the robot.

Enabling the TCP Server connection.

Bringing the robot to its home position.

Sending control commands through Python socket scripts.

4. Camera and Marker Setup

Connect the AI Kit camera to your system.

Place two arUco markers in the robot’s workspace for path referencing.

5. Path Planning and Execution

Plan a linear path between the two marker positions in the digital twin.

Verify the robot’s motion through simulation before executing it on the physical robot.

Ensure robot calibration is accurate before execution.

Deliverables

Include the following in your repository:

A detailed report with all relevant kinematic equations and design documentation.

All program files used for simulation, path planning, and socket communication.

A demonstration video showing the robot performing the planned motion.

