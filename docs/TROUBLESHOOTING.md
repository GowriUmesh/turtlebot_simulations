# Troubleshooting Guide

## Common Issues & Solutions

### Docker Build Issues

#### Problem: Build fails with dependency errors

**Solution:**

```bash
# Clear Docker build cache and rebuild
docker build --no-cache -t turtlebot3-sim:latest -f docker/Dockerfile .

# Or do a complete rebuild
rm -rf turtlebot_ws/build turtlebot_ws/install
docker build -t turtlebot3-sim:latest -f docker/Dockerfile .
```

#### Problem: Out of disk space during build

**Solution:**

```bash
# Clean up Docker system
docker system prune -a

# Check available disk space
df -h

# Free up space if needed
docker rmi $(docker images -q)
```

---

### GUI & Display Issues

#### Problem: Cannot see Gazebo/RViz in container

```bash
# Allow X11 connections
xhost +local:root

# Run with proper X11 forwarding
docker run -it \
  --net=host \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  turtlebot3-sim:latest \
  /bin/bash
```


#### Problem: X11 socket permission denied

**Solution:**

```bash
# Grant world-writable access to X11 socket
chmod 777 /tmp/.X11-unix/

# Or use xhost to explicitly allow
xhost +local:
```

---


### Joystick/Teleoperation Issues

#### Problem: Joystick not detected

**Solution:**

```bash
# Check if joystick is connected
ls -la /dev/input/js*

# If no js* files appear, the joystick isn't detected

# Install joystick tools
sudo apt-get install joystick

# Test joystick
jstest /dev/input/js0
```

#### Problem: Joystick not working in container

**Solution:**

```bash
# Run container with device access
docker run -it --privileged \
    --net=host \
    --device=/dev/input/js0 \
    -e DISPLAY=$DISPLAY \
    -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
    --gpus=all \
    turtlebot3-sim:latest
```

#### Problem: Teleop node crashes or doesn't respond

**Solution:**

```bash
# Check if teleop_twist_joy is installed
ros2 pkg list | grep teleop

# Verify joystick configuration
ros2 launch teleop_twist_joy teleop-launch.py joy_config:=xbox

# Check joy node output
ros2 node list | grep joy
```

---

### RViz Issues

#### Problem: RViz launches but shows nothing

**Solution:**

```bash
# Reset RViz configuration
rm ~/.rviz2/default.rviz

# Launch and manually add displays
ros2 launch bot_bringup bot_bringup.launch.py use_rviz:=true

# In RViz:
# 1. Add -> Robot Model (set to /tf)
# 2. Add -> TF (to see frame transforms)
# 3. Add -> Odometry (to see trajectory)
```

## Debug Commands

### Check System Information

```bash
# ROS 2 version
ros2 --version

# Installed ROS 2 packages
ros2 pkg list | head -20

# Active ROS nodes
ros2 node list

# Active ROS topics
ros2 topic list

# ROS 2 compute graph
rqt_graph
```

### Monitor Simulation

```bash
# Watch topic messages in real-time
ros2 topic echo /odom

# Show topic publication rate
ros2 topic hz /cmd_vel

# Get topic information
ros2 topic info /odom

# View node parameters
ros2 param list /gazebo
```

---
