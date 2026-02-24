# 🐢 TurtleBot3 Simulation Playground  
*A containerized ROS 2 robotics lab for building, testing, and occasionally breaking robots safely.*

![ROS2](https://img.shields.io/badge/ROS2-Jazzy-blue)
![Gazebo](https://img.shields.io/badge/Gazebo-2024-orange)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Status](https://img.shields.io/badge/Project-Active-success)


## 🎯 Overview

This repository is my end-to-end **TurtleBot3 simulation environment**  

I built this project to create a clean, reproducible robotics development lab that I can spin up anytime - without dependency issues, broken environments, or “works on my machine” problems.

It provides:

- **Gazebo Simulation**: Full physics-based 3D simulation environment with a house world
- **RViz Visualization**: 3D visualization and monitoring of robot state and sensor data
- **Teleoperation**: Joystick/gamepad control interface via `teleop_twist_joy`
- **Docker Support**: Containerized environment ensuring consistent setup across systems

It serves as:

- 🧠 A robotics experimentation sandbox  
- 🧪 A safe environment for testing control ideas 
- 🧱 A modular ROS 2 launch architecture  
- 🚀 A foundation for SLAM and Navigation2 integration  

This project reflects my hands-on learning journey!


## ✨ What This Project Is (And Isn’t)

|  **What it is**  |  **What it isn’t (yet)** |
|---|---|
| A structured ROS 2 workspace | A full autonomous navigation stack |
| A fully containerized simulation environment | A production-ready robotics system |
| Gazebo house world simulation | A multi-robot orchestration framework |
| Optional RViz visualization & joystick teleoperation |  |


It's a clean foundation for expanding into autonomous navigation.
This is an evolving robotics sandbox , intentionally modular and extensible.


## 📦 Prerequisites

### Docker Setup (Recommended)
- Docker Engine 20.10+
- Docker Compose (optional)
- X11 display support (for GUI applications)
- 4GB+ available RAM
- 20GB+ disk space

### Local Setup
- Ubuntu 24.04 LTS (or compatible Linux distribution)
- ROS 2 Jazzy installed
- Python 3.10+
- Gazebo 2024+ (gazebo-full package)
- 8GB+ RAM recommended
- 30GB+ free disk space

## 📁 Project Structure

```
turtlebot_simulations/
├── README.md                           # This file
├── turtlebot_ws/                       # ROS 2 Colcon workspace
│   ├── src/
│   │   └── bot_bringup/                # Main ROS 2 package
│   │       ├── bot_bringup/            # Python package module
│   │       │   └── __init__.py
│   │       ├── launch/
│   │       │   └── bot_bringup.launch.py  # Main launch file
│   │       ├── resource/               # Package resources
│   │       ├── package.xml             # ROS 2 package manifest
│   │       ├── setup.py                # Python setup configuration
│   │       └── setup.cfg               # Setup configuration   
├── docker/
│   ├── Dockerfile                      # Docker image definition
│   └── docker_entrypoint.sh            # Container entrypoint script
└── docs/                              

```

## 🚀 Installation


## Docker Setup (Recommended)

<div style="max-height: 600px; overflow-y: auto; padding: 20px; border: 1px solid #ccc; border-radius: 8px; ">

#### 1. Build the Docker Image

```bash
git clone https://github.com/GowriUmesh/turtlebot_simulations.git
cd turtlebot_simulations
docker build -t turtlebot3-sim:latest -f docker/Dockerfile .
```
Literally that's it for the setup part !
---

</div>


### Local Setup

<div style="max-height: 600px; overflow-y: auto; padding: 20px; border: 1px solid #ccc; border-radius: 8px; ">

#### 1. Install ROS 2 Jazzy

Follow the [official ROS 2 Jazzy installation guide](https://docs.ros.org/en/jazzy/Installation.html)

#### 2. Clone the Repository

```bash
git clone https://github.com/GowriUmesh/turtlebot_simulations.git
```

#### 3. Install Dependencies

```bash
# Update package lists
sudo apt-get update

# Install system dependencies
sudo apt-get install -y \
  python3-colcon-common-extensions \
  ros-jazzy-turtlebot3-gazebo \
  ros-jazzy-turtlebot3-description \
  ros-jazzy-turtlebot3-bringup \
  ros-jazzy-teleop-twist-joy \
  joystick \
  python3-pip
```

#### 4. Build the Workspace

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```
</div>

## 📖 Usage Guide

### Launch the Simulation

The main launch file is `bot_bringup.launch.py` with configurable parameters:

```
ros2 launch bot_bringup bot_bringup.launch.py \
  use_sim_time:=true\
  model:='burger'\
  use_rviz:=false \
  use_teleop:=true
```

### Launch Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model` | string | `burger` | TurtleBot3 model |
| `use_sim_time` | bool | `true` | Use Gazebo simulation time (required for accurate simulation) |
| `use_rviz` | bool | `false` | Launch RViz2 visualization tool |
| `use_teleop` | bool | `false` | Launch joystick teleoperation controller |

### Teleoperation Controls

When `use_teleop:=true`:

| Button/Stick | Action |
|-------------|--------|
| **Left Stick (Y-axis)** | Move Forward/Backward |
| **Left Stick (X-axis)** | Turn Left/Right |
| **X** | Enable/Disable controller |

**Note:** Ensure the joystick is connected and properly configured:
```bash
# List connected joysticks
ls -l /dev/input/js*

# Test joystick
jstest /dev/input/js0
```

## 🎮 Quick Start

### Docker Quick Start

```bash
# 1. Build image
docker build -t turtlebot3-sim:latest -f turtlebot_simulations/docker/Dockerfile .

# 2. Allow X11 (Linux)
xhost +local:root

# 3. Run container
docker run -it --privileged \
    --net=host \
    --device=/dev/input/js0 \
    -e DISPLAY=$DISPLAY \
    -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
    --gpus=all \
    turtlebot3-sim:latest

# 4. Inside container, run:
ros2 launch bot_bringup bot_bringup.launch.py use_teleop:=true
```

### Local Quick Start

```bash
# 1. Navigate to workspace
cd ~/turtlebot_ws

# 2. Source ROS 2 and workspace
source /opt/ros/jazzy/setup.bash
source install/setup.bash

# 3. Launch simulation
ros2 launch bot_bringup bot_bringup.launch.py use_teleop:=true
```


## 📚 Resources

- [ROS 2 Jazzy Documentation](https://docs.ros.org/en/jazzy/)
- [TurtleBot3 Documentation](https://emanual.robotis.com/docs/en/platform/turtlebot3/overview/)
- [Gazebo Documentation](https://gazebosim.org/docs)
- [RViz2 Documentation](https://github.com/ros2/rviz)
- [Teleop Twist Joy](https://github.com/ros2/teleop_twist_joy)

## 🚀 Future Roadmap

 - SLAM Toolbox integration
 - Navigation2 stack
 - Custom Gazebo worlds
 - CI for Docker builds
---

**Last Updated:** February 20, 2026

For issues, questions, or suggestions, please open an issue on the repository.
