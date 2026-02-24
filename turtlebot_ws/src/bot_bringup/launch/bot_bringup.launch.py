#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

from launch.conditions import IfCondition

def generate_launch_description():

    model = LaunchConfiguration('model')
    use_sim_time = LaunchConfiguration('use_sim_time')
    use_teleop = LaunchConfiguration('use_teleop')
    use_rviz = LaunchConfiguration('use_rviz')
    # Declare arguments
    declare_model = DeclareLaunchArgument(
        'model',
        default_value='burger',
        description='TurtleBot3 model'
    )

    declare_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )

    declare_teleop = DeclareLaunchArgument(
    'use_teleop',
    default_value='false',
    description='Launch joystick teleop'
    )

    declare_rviz = DeclareLaunchArgument(
        'use_rviz', default_value='false', description='Launch RViz'
    )

    # Set environment variable
    set_model_env = SetEnvironmentVariable(
        name='TURTLEBOT3_MODEL',
        value=model
    )

    quiet_ros = SetEnvironmentVariable(
        name='RCUTILS_LOGGING_SEVERITY_THRESHOLD',
        value='ERROR'
    )
    
    # Suppress Gazebo logs
    quiet_gz = SetEnvironmentVariable(
        name='GZ_LOG_LEVEL',
        value='error'
    )

    # Suppress Qt GUI warnings
    quiet_qt = SetEnvironmentVariable(
        name='QT_LOGGING_RULES',
        value='*.warning=false'
    )

    # Include Gazebo house world
    gazebo_house = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('turtlebot3_gazebo'),
                'launch',
                'turtlebot3_house.launch.py'
            ])
        ),
        launch_arguments={
            'verbose': 'false'
        }.items()
    )

    # Include RViz
    rviz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('turtlebot3_bringup'),
                'launch',
                'rviz2.launch.py'
            ])
        ),
        launch_arguments={
            'use_sim_time': use_sim_time
        }.items(),
        condition=IfCondition(use_rviz)
    )
    teleop = IncludeLaunchDescription(
    PythonLaunchDescriptionSource(
        PathJoinSubstitution([
            FindPackageShare('teleop_twist_joy'),
            'launch',
            'teleop-launch.py'
        ])
    ),
    launch_arguments={
        'joy_config': 'xbox',
        'publish_stamped_twist': 'true'
    }.items(),
    condition=IfCondition(use_teleop)
    )

    return LaunchDescription([
        declare_model,
        declare_sim_time,
        declare_rviz,
        # quiet_ros,
        # quiet_gz,
        # quiet_qt,
        set_model_env,
        gazebo_house,
        rviz,
        declare_teleop,
        teleop
    ])
