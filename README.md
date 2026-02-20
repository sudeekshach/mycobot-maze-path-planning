# MyCobot Pro 600 — Maze Path Planning & Digital Twin

This project demonstrates autonomous maze navigation using the **MyCobot Pro 600 robotic arm** by integrating computer vision, algorithmic path planning, inverse kinematics, and real-world robot execution.

The system generates a maze, computes a solution path, converts it into real-world coordinates, validates the motion using a digital twin in MATLAB/Simulink, and finally executes the trajectory on the physical robot via socket communication.

---

## 🚀 Key Features

- Maze generation and algorithmic solving  
- Image processing pipeline for path extraction  
- Waypoint generation in real-world coordinates  
- Digital twin simulation using MATLAB & Simulink  
- Forward and inverse kinematics validation  
- Joint angle computation and trajectory planning  
- Real robot execution via socket programming  
- Simulation vs real-world trajectory comparison  

---

## 🧠 System Pipeline

1. Capture maze image  
2. Process image and solve maze  
3. Generate waypoints  
4. Convert coordinates to robot workspace  
5. Simulate trajectory in digital twin  
6. Compute inverse kinematics  
7. Export joint angles  
8. Send commands to robot for execution  

---

## 🛠 Tech Stack

- Python (OpenCV, NumPy, Pandas)
- MATLAB & Simulink
- Robotics Toolbox
- Socket Communication
- MyCobot Pro 600
- Digital Twin methodology

---

## 📁 Repository Structure

```
mycobot-maze-path-planning/
│
├── python/          # Maze processing and trajectory generation
├── matlab/          # Digital twin simulation and IK
├── robot_model/     # Simulink model and robot configuration
└── README.md
```

---

## ▶️ How to Run

### Python pipeline

```bash
cd python
python run_pipeline.py
```

This generates:

- real_world_path.csv  
- trajectory waypoints  

---

### MATLAB simulation

Open:

```
myCobot_Pro_600.slx
```

Run simulation to generate:

```
angles.csv
```

---

### Robot execution

Use socket script to send joint angles to the MyCobot Pro 600.

---

## 📊 Results

- Accurate waypoint tracking  
- Smooth trajectory generation  
- Collision-free simulation  
- Strong alignment between digital twin and real robot execution  
- Successful return to home position after maze completion  

---

## 🔬 Concepts Demonstrated

- Robot path planning  
- Perception → Planning → Control pipeline  
- Digital twin validation  
- Inverse kinematics in real systems  
- System integration for robotics deployment  

---

## 🌱 Future Improvements

- Larger maze environments  
- Dynamic obstacle avoidance  
- ROS2 integration  
- Vision-based closed-loop control  
- SLAM-based navigation  
- Learning-based path planning  

---

## ⭐ Why This Project Matters

This project demonstrates full-stack robotics system design — from perception and planning to simulation validation and real hardware execution — a critical capability for real-world robotic deployment.
