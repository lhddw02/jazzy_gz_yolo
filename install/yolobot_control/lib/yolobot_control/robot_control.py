#!/usr/bin/python3
import sys
import termios
import tty
import threading

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

vel_msg = Twist()

# Utility to capture keyboard input
def get_key():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return ch


class Commander(Node):
    def __init__(self):
        super().__init__('commander')
        self.publisher_ = self.create_publisher(Twist, '/yolobot/cmd_vel', 10)
        timer_period = 0.02  # 50 Hz
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        global vel_msg
        self.publisher_.publish(vel_msg)


class KeyboardController(Node):
    def __init__(self):
        super().__init__('keyboard_controller')
        self.thread = threading.Thread(target=self.key_loop, daemon=True)
        self.thread.start()

    def key_loop(self):
        global vel_msg
        print("Use WASD keys to move, Q to quit")
        while rclpy.ok():
            key = get_key()
            if key == 'w':        # forward
                vel_msg.linear.x = 1.0
                vel_msg.angular.z = 0.0
            elif key == 's':      # backward
                vel_msg.linear.x = -1.0
                vel_msg.angular.z = 0.0
            elif key == 'a':      # turn left
                vel_msg.linear.x = 0.0
                vel_msg.angular.z = 1.0
            elif key == 'd':      # turn right
                vel_msg.linear.x = 0.0
                vel_msg.angular.z = -1.0
            elif key == ' ':      # stop
                vel_msg.linear.x = 0.0
                vel_msg.angular.z = 0.0
            elif key == 'q':      # quit
                print("Exiting keyboard control...")
                rclpy.shutdown()
                break


if __name__ == '__main__':
    rclpy.init(args=None)

    commander = Commander()
    keyboard_controller = KeyboardController()

    executor = rclpy.executors.MultiThreadedExecutor()
    executor.add_node(commander)
    executor.add_node(keyboard_controller)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass

    rclpy.shutdown()
