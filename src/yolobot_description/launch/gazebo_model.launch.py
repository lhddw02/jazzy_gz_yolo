import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node
import xacro

def generate_launch_description():
    # Get the package directory
    pkg_mobile_robot = get_package_share_directory('yolobot_description')

    xacro_file = os.path.join(pkg_mobile_robot, 'robot', 'new_yolobot.xacro')

    # Process the xacro file to generate the URDF
    robot_description_config = xacro.process_file(xacro_file)

    # Include the Gazebo launch file
    gz_ros_pkg_launch = PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('yolobot_gazebo'), 'launch', 'start_world_launch.py')
        )
    
    gazebo_launch = IncludeLaunchDescription(
        gz_ros_pkg_launch
    )

    # Gazebo node
    spawnModelNodeGazebo = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'differential_drive_mobile_robot',
        ],
        output='screen',
    )

    # Define the robot state publisher node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description_config.toxml(),
            'use_sim_time': True
            
            }],
    )

    start_gazebo_ros_bridge_cmd = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
            "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
            "tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_Vector",
            "joint_states@sensor_msgs/msg/JointState@gz.msgs.Model",
            "clock@rosgraph_msgs/msg/Clock@gz.msgs.Clock",
            #camera topics
            "/world/yolo_test_world/model/differential_drive_mobile_robot/link/base_link/sensor/camera/image@sensor_msgs/msg/Image@gz.msgs.Image", 
            "/world/yolo_test_world/model/differential_drive_mobile_robot/link/base_link/sensor/camera/camera_info@sensor_msgs/msg/CameraInfo@gz.msgs.CameraInfo",
        ],
        output='screen',
    )

    # Create and return the launch description
    ld = LaunchDescription()

    ld.add_action(gazebo_launch)
    ld.add_action(robot_state_publisher_node)
    ld.add_action(spawnModelNodeGazebo)
    
    ld.add_action(start_gazebo_ros_bridge_cmd)

    return ld