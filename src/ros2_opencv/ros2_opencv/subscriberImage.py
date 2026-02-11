import cv2 

import rclpy
from sensor_msgs.msg import Image
from rclpy.node import Node
from cv_bridge import CvBridge

class SubscriberNodeClass(Node):

    # constructor
    def __init__(self):
        super().__init__('camera_subscriber_node')

        self.bridgeObject = CvBridge()

        self.topicNameFrames='topic_camera_image'

        self.queueSize=20
        
        # create subscriber
        #self.subscription = self.create_subscription(Image, 'camera/image', self.listener_callbackFunction, 10)
        self.subscription = self.create_subscription(Image, self.topicNameFrames, self.listener_callbackFunction, self.queueSize)
        self.subscription  # prevent unused variable warning

    def listener_callbackFunction(self, ros2MessageImage):
        self.get_logger().info('Received image frame')

        # convert ROS2 image message to OpenCV image
        frame = self.bridgeObject.imgmsg_to_cv2(ros2MessageImage, desired_encoding="bgr8")

        cv2.imshow("Camera Image Window", frame)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)

    subscriberNodeObject = SubscriberNodeClass()

    rclpy.spin(subscriberNodeObject)

    subscriberNodeObject.destroy_node()
    cv2.destroyAllWindows()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
    