#!/usr/bin/python3
# -*- coding: utf-8 -*-
import os


from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    ###############################################
    default_world_file = 'yolo_test.world'
    package_name_gazebo = 'yolobot_gazebo'
    gazebo_worlds_path = 'worlds'
    pkg_share_gazebo = FindPackageShare(package=package_name_gazebo).find(package_name_gazebo)
    world_file = LaunchConfiguration('world_file')

    pkg_ros_gz_sim = FindPackageShare(package='ros_gz_sim').find('ros_gz_sim')

    world_path = PathJoinSubstitution([
        pkg_share_gazebo,
        gazebo_worlds_path,
        world_file
    ])

    ###############################################
    
    pkg_yolobot_gazebo = get_package_share_directory('yolobot_gazebo')


    # Gazebo launch 
    start_gazebo_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py')),
        launch_arguments={
            'gz_args': [' -r -v 4 ', world_path],
            'on_exit_shutdown': 'true'
        }.items()
    )
     
    declare_world_cmd = DeclareLaunchArgument(
        name='world_file',
        default_value=default_world_file,
        description='World file name (e.g., empty.world, house.world, pick_and_place_demo.world)')

    ld = LaunchDescription()

    ld.add_action(declare_world_cmd)
    ld.add_action(start_gazebo_cmd)
    

    return ld