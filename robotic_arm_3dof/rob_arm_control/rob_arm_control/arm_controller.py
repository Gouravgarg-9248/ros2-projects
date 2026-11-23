#!/usr/bin/env python3


# Publisher Node 

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from sensor_msgs.msg import JointState


class Publisher(Node):

    def __init__(self):
        super().__init__('arm_controller')

        # Motor Temperature:

        self.motor_temp = 35.0
        self.temp_pub = self.create_publisher(Float32, "/motor_temperature", 10)

        # Joint States:

        self.joint_pub = self.create_publisher(JointState, "/jointstate", 10)

        # Timer:

        self.timer = self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        temp_msg = Float32()
        temp_msg.data = self.motor_temp

        self.get_logger().info(f"motor temp = {temp_msg.data}")

        self.temp_pub.publish(temp_msg)
        self.motor_temp += 0.5



def main():
    rclpy.init()
    node = Publisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()