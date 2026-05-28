# Drone Analysis and Visualization with AirSim

## Overview

This project focuses on autonomous drone flight simulation, trajectory recording, sensor logging, and post-flight visualization using Microsoft AirSim and Python.

The main objective is to:

* Simulate drone flights inside AirSim environments
* Collect trajectory and sensor data during flight
* Record image frames from the drone camera
* Replay recorded images as a video-like visualization using OpenCV
* Analyze drone movement and telemetry data using Python
* Generate visualizations from recorded flight logs

This project can be used for:

* Research projects
* Autonomous navigation experiments
* Computer vision testing
* Drone telemetry analysis
* AI/ML dataset collection
* Flight path analysis

---

# Technologies Used

* Python
* Microsoft AirSim
* Unreal Engine
* OpenCV
* Pandas
* Matplotlib
* NumPy

---

# Project Structure

```text
project-root/
│
├── analytics/
│   ├── CollectData.py
│   ├── survey_log.csv
│   └── visualization scripts
│
├── PythonClient/
│   └── multirotor/
│       ├── survey.py
│       ├── custom flight scripts
│       └── trajectory analysis scripts
│
├── AirSim recordings/
│   ├── airsim_rec.txt
│   └── captured images
│
├── figures/
│   └── generated plots and graphs
│
├── settings.json
│
└── README.md
```

---

# Features

## 1. Autonomous Drone Flight

The drone can:

* Take off automatically
* Follow predefined paths
* Generate randomized trajectories
* Fly surveys across environments
* Orbit or patrol selected areas
* Record flight telemetry during execution

Example flight scripts:

* `survey.py`
* Custom multirotor scripts
* Path generation scripts

---

## 2. Data Collection

During flight, the project collects:

* Position coordinates (X, Y, Z)
* Velocity
* Orientation
* Timestamped telemetry
* Camera images
* Sensor readings

Data is stored in:

### `airsim_rec.txt`

Contains:

* Drone trajectory
* Position logs
* Orientation logs
* Recording timestamps

### `survey_log.csv`

Contains:

* Sensor analytics
* Additional flight metrics
* Logged experiment data

---

## 3. Image Recording and Playback

AirSim recording generates sequential image frames during drone flight.

The project includes OpenCV-based visualization scripts that:

* Read recorded images in order
* Display frames continuously
* Simulate video playback
* Allow inspection of drone camera output

This is useful for:

* Computer vision experiments
* Dataset inspection
* Object detection testing
* Environment observation

---

## 4. Flight Path Visualization

Trajectory visualization scripts generate plots showing:

* Drone movement over time
* Flight trajectory
* Altitude changes
* Sensor measurements
* Comparative analytics

Libraries used:

* Matplotlib
* Pandas

Example visualizations:

* 2D trajectory plots
* 3D flight path visualization
* Time-series sensor graphs

---

# Installation

## Prerequisites

Before running the project, install:

* Python 3.10+
* Microsoft AirSim
* Unreal Engine environment
* pip

---

## Clone Repository

```bash
git clone <repository-url>
cd <project-folder>
```

---

## Install Dependencies

```bash
pip install airsim
pip install opencv-python
pip install pandas
pip install matplotlib
pip install numpy
```

Or:

```bash
pip install -r requirements.txt
```

---

# AirSim Setup

## 1. Install AirSim

Follow the official documentation:

[https://github.com/microsoft/AirSim](https://github.com/microsoft/AirSim)

---

## 2. Launch Unreal Environment

Example environments:

* Neighborhood
* Blocks
* City
* Custom environments

---

## 3. Configure `settings.json`

Example:

```json
{
  "SettingsVersion": 1.2,
  "SimMode": "Multirotor",
  "ClockSpeed": 1.0,
  "Vehicles": {
    "Drone1": {
      "VehicleType": "SimpleFlight"
    }
  }
}
```

---

# Running the Project

## Run a Survey Flight

```bash
python survey.py
```

This will:

* Connect to AirSim
* Arm the drone
* Take off
* Execute a flight path
* Record telemetry
* Save image frames

---

## Enable Recording

Inside AirSim:

1. Press the Record button before flight
2. Run the flight script
3. Stop recording after completion

Generated files:

* `airsim_rec.txt`
* Captured images

---

# Visualizing Recorded Images

Example OpenCV playback script:

```python
import cv2
import os

image_folder = "recorded_images"
images = sorted(os.listdir(image_folder))

for image_name in images:
    img = cv2.imread(os.path.join(image_folder, image_name))
    cv2.imshow("Drone View", img)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
```

This creates a video-like playback of the recorded drone camera feed.

---

# Example Data Analysis

Example trajectory plotting:

```python
import pandas as pd
import matplotlib.pyplot as plt

trajectory = pd.read_csv("airsim_rec.txt", sep='\t')

plt.plot(trajectory['POS_X'], trajectory['POS_Y'])
plt.xlabel('X Position')
plt.ylabel('Y Position')
plt.title('Drone Trajectory')
plt.show()
```

---

# Research Applications

This project supports research in:

* Autonomous navigation
* Drone perception systems
* Computer vision
* Reinforcement learning
* Path planning
* Sensor fusion
* Flight analytics
* Simulation-based AI training

---

# Current Progress

Implemented:

* AirSim drone connection
* Autonomous flight scripts
* Flight recording
* Telemetry logging
* Image playback visualization
* Trajectory plotting

Potential future improvements:

* Real-time object detection
* SLAM integration
* Multi-drone coordination
* Deep learning-based navigation
* Collision avoidance systems
* Real-time dashboard visualization
* ROS integration

---

# Troubleshooting

## Error: `fatal: not a git repository`

Initialize Git first:

```bash
git init
```

Then add the remote:

```bash
git remote add origin <repository-url>
```

---

## AirSim Connection Issues

Make sure:

* Unreal Engine environment is running
* AirSim plugin is enabled
* `settings.json` is configured correctly
* Port conflicts do not exist

---

## Images Not Playing Correctly

Check:

* Image paths are correct
* Frames are sorted properly
* OpenCV is installed

---

# Future Goals

* Create reproducible datasets for ML research
* Improve autonomous path generation
* Add advanced telemetry analytics
* Integrate AI-based navigation systems
* Develop automated experiment pipelines

---

# References

* AirSim Documentation:
  [https://microsoft.github.io/AirSim/](https://microsoft.github.io/AirSim/)

* AirSim GitHub Repository:
  [https://github.com/microsoft/AirSim](https://github.com/microsoft/AirSim)

* OpenCV Documentation:
  [https://opencv.org/](https://opencv.org/)

---

# Author

Angel Feliz

Computer Science Research Project

University-based drone simulation and analytics research using AirSim and Python.
