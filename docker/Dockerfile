# Base image: ROS 2 Jazzy full desktop with Gazebo
FROM ros:jazzy

# # Arguments for user
ARG USERNAME=rosuser
ARG USER_UID=1001
ARG USER_GID=$USER_UID

# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install common dependencies
RUN apt-get update && apt-get install -y \
    joystick \
    python3-colcon-common-extensions \
    python3-pip \
    git \
    vim \
    wget \
    x11-utils \
    ros-jazzy-teleop-twist-joy \
    ros-jazzy-turtlebot3-gazebo \
    ros-jazzy-turtlebot3-description \
    ros-jazzy-turtlebot3-bringup \
    && rm -rf /var/lib/apt/lists/*

# Set environment variables for TurtleBot3
ENV TURTLEBOT3_MODEL=burger
ENV ROS_DOMAIN_ID=0
ENV ROS_NAMESPACE=/tb3

# Create a non-root user
RUN groupadd --gid $USER_GID $USERNAME \
    && useradd --uid $USER_UID --gid $USER_GID -m $USERNAME \
    && usermod -aG sudo $USERNAME
RUN usermod -aG sgx $USERNAME

# Switch to non-root user
USER $USERNAME
WORKDIR /home/$USERNAME
RUN chown $USERNAME:$USERNAME /home/$USERNAME

# Copy workspace into container
COPY --chown=$USERNAME:$USERNAME turtlebot_simulations turtlebot_simulations

# Build the workspace

RUN cd /home/$USERNAME/turtlebot_simulations/turtlebot_ws && \
    /bin/bash -c "source /opt/ros/jazzy/setup.bash && colcon build --symlink-install"
# Source ROS2 and workspace automatically
RUN echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
RUN echo "source /home/$USERNAME/turtlebot_simulations/turtlebot_ws/install/setup.bash" >> ~/.bashrc

# Entrypoint for GUI support
RUN chmod +x /home/$USERNAME/turtlebot_simulations/docker/docker_entrypoint.sh
ENTRYPOINT ["/home/rosuser/turtlebot_simulations/docker/docker_entrypoint.sh"]
CMD ["/bin/bash"]
