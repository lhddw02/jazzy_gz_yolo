#!/usr/bin/python3
# -*- coding: utf-8 -*-
import os
import sys
import rclpy
#from gazebo_msgs.srv import SpawnEntity
from launch_ros.actions import Node

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('minimal_client')

    gz_spawn_entity_node = Node(
        package='ros_gz_sim',
        executable='create', # Replaces spawn_entity.py
        name='spawn_entity',
        arguments=['-world', 'world_name', '-entity', 'yolobot', '-file', 'model_path', '-x', '0', '-y', '0', '-z', '0'],
        output='screen'
    )

    #cli = node.create_client(SpawnEntity, '/spawn_entity')

    content = ""
    if sys.argv[1] is not None:
        with open(sys.argv[1], 'r') as content_file:
            content = content_file.read()

    """
    req = SpawnEntity.Request()
    req.name = "yolobot"
    req.xml = content
    req.robot_namespace = ""
    req.reference_frame = "world"
    """

    while not cli.wait_for_service(timeout_sec=1.0):
        node.get_logger().info('service not available, waiting again...')

    future = cli.call_async(req)
    rclpy.spin_until_future_complete(node, future)

    if future.result() is not None:
        node.get_logger().info(
            'Result ' + str(future.result().success) + " " + future.result().status_message)
    else:
        node.get_logger().info('Service call failed %r' % (future.exception(),))

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
