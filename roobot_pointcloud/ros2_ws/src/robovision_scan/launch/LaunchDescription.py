from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os

def generate_launch_description():
    pkg_share = FindPackageShare('robovision_scan').find('robovision_scan')
    world_path = os.path.join(pkg_share, 'worlds', 'barrel.world')
    xacro_file = os.path.join(pkg_share, 'urdf', 'robot.xacro')

    # Convert xacro → urdf
    robot_description = Command(['xacro ', xacro_file])

    # Launch Gazebo with barrel.world
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                FindPackageShare('gazebo_ros').find('gazebo_ros'),
                'launch',
                'gazebo.launch.py'
            )
        ),
        launch_arguments={'world': world_path}.items(),
    )

    # Spawn robot near barrel
    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'vision_bot',
            '-x', '2.0',     # 2m to the right of barrel
            '-y', '0.0',     # aligned with barrel on Y
            '-z', '0.1',     # slightly above ground
            '-Y', '3.14'     # yaw: face toward barrel
        ],
        output='screen',
    )

    return LaunchDescription([
        gazebo,
        spawn_robot
    ])