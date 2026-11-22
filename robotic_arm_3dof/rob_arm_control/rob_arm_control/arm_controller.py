#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from sensor_msgs.msg import JointState


class Publisher(Node):

    def __init__(self):
        super().__init__('arm_controller')

        self.temp_pub = self.create_publisher(Float32, "/motor_temperature", 10)

        self.joint_pub = self.create_publisher(JointState, "/jointstate", 10)

        self.timer = self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        pass



def main():
    rclpy.init()
    node = Publisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()