#!/bin/bash
set -e

# ROS 2 environment
source /opt/ros/jazzy/setup.bash
source /home/rosuser/turtlebot_simulations/turtlebot_ws/install/setup.bash

# Run any command passed to docker
exec "$@"
