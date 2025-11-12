#  Voice-Controlled 6-DOF Robotic Arm using ROS2 and Alexa Integration

A **6 Degree of Freedom (DOF) Robotic Arm** designed to perform autonomous and voice-controlled operations using **ROS2** and **Amazon Alexa**.  
This robotic arm can be **mounted on any mobile robot platform**, enabling flexible movement and manipulation for applications in **defense, healthcare, industry, and service robotics**.

---

## Project Overview

This project focuses on developing a **ROS2-controlled robotic manipulator** that can be operated using **voice commands through Amazon Alexa**.  
The arm’s motion and trajectory are handled using the **MoveIt2 framework**, while **RViz** and **Gazebo** are used for simulation, visualization, and planning.  

The system is designed such that:
- The **Arduino** handles low-level actuation (servo/stepper control).
- The **Raspberry Pi** runs ROS2 nodes and connects to the **Alexa Skill** over the network for voice-based commands.
- The setup allows smooth control for pick-and-place or inspection tasks via natural speech.

---

##  Specifications

| Feature | Description |
|----------|-------------|
| **Degrees of Freedom** | 6 (Base, Shoulder, Elbow, Wrist-1, Wrist-2, Gripper) |
| **Control Interface** | Amazon Alexa via Wi-Fi |
| **Simulation** | Gazebo |
| **Motion Planning** | MoveIt2 |
| **Visualization** | RViz2 |
| **Communication** | ROS2 Topics & Services |
| **Programming** | Arduino IDE + Python (ROS2 Nodes) |
| **Network Control** | MQTT / WebSocket bridge with Alexa Skill |

---

##  Hardware Components

- **Raspberry Pi** (as main control computer)
- **Arduino Board** (for motor control)
- **6 DOF Robotic Arm** (custom design)
- **Servo Motors & Stepper Motors** (for each joint)
- **Encoders** (for position feedback)
- **Joints & Frame Structure** (3D printed or aluminum)
- **Wi-Fi Module** (for network connectivity)
- **Power Supply** (battery or adapter)

---

##  Software Stack

- **ROS2 (Foxy/Humble)** — Core robotics middleware  
- **MoveIt2** — Motion planning and kinematics  
- **Gazebo** — Simulation environment  
- **RViz2** — Visualization and motion preview  
- **RQT Graph** — Node and topic visualization  
- **Arduino IDE** — Firmware programming for actuators  
- **Amazon Developer Console** — For Alexa Skill creation  
- **AWS Lambda / MQTT Bridge** *(optional)* — To connect Alexa with ROS2 network  

---

##  Features

-  **Voice Control via Alexa** — “Alexa, move the robot arm to pick the object.”  
-  **6-DOF Motion** — Smooth inverse kinematics and trajectory execution through MoveIt2  
-  **Network Integration** — Control robot remotely through Wi-Fi  
-  **Modular Design** — Can be integrated on any mobile robot base  
-  **Simulation + Real Hardware** — Tested both in Gazebo and on real hardware  
-  **Feedback Loop** — Encoder-based control for precision  
-  **Expandable System** — Can integrate vision or gripper automation for pick-place tasks  

---

##  System Architecture

