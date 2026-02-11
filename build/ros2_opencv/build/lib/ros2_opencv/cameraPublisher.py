import cv2 

import rclpy
from sensor_msgs.msg import Image
from rclpy.node import Node
from cv_bridge import CvBridge

class PublisherNodeClass(Node):

    # constructor
    def __init__(self):
        super().__init__('camera_publisher_node')

        self.cameraDeviceNumber = 0
        self.camera = cv2.VideoCapture(self.cameraDeviceNumber)

        self.bridgeObject = CvBridge()

        self.topicNameFrames='topic_camera_image'

        self.queueSize=20
        
        # create publisher
        #self.publisher_ = self.create_publisher(Image, 'camera/image', 10)
        self.publisher_ = self.create_publisher(Image, self.topicNameFrames, self.queueSize)

        self.periodCommunication = 0.02

        self.timer = self.create_timer(self.periodCommunication, self.timer_callbackFunction)

        # counter checking number of images published
        self.i = 0

        # create timer
        #timer_period = 0.1  # seconds
        #self.timer = self.create_timer(timer_period, self.timer_callback)
        
    def timer_callbackFunction(self):
        ret, frame = self.camera.read()
        frame = cv2.resize(frame, (640, 480), interpolation=cv2.INTER_CUBIC)

        if ret == True:
            # convert OpenCV image to ROS2 message
            ros2MessageImage = self.bridgeObject.cv2_to_imgmsg(frame, encoding="bgr8")

            # publish image message
            self.publisher_.publish(ros2MessageImage)

            self.get_logger().info('Published image number: "%d"' % self.i)
            self.i += 1
        else:
            self.get_logger().info('No image from camera. Check camera connection.')

def main(args=None):
    rclpy.init(args=args)

    publisherNodeObject = PublisherNodeClass()

    rclpy.spin(publisherNodeObject)

    publisherNodeObject.camera.release()

    publisherNodeObject.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
