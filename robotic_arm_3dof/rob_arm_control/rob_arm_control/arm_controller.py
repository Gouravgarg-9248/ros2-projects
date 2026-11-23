#!/usr/bin/env python3


# Publisher Node 

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32
from sensor_msgs.msg import JointState

from math import sin

#************************************************************


class Publisher(Node):

    def __init__(self):
        super().__init__('arm_controller')

        # Motor Temperature:---------------------------------

        self.motor_temp = 35.0
        self.temp_pub = self.create_publisher(Float32, "/motor_temperature", 10)

        # Joint States:--------------------------------------

        self.joint_names = ['joint_1', 'joint_2', 'joint_3']
        self.current_angles = [0.0, 0.0, 0.0]
        self.t = 0.0
        self.joint_pub = self.create_publisher(JointState, "/joint_states", 10)

        # Timer:---------------------------------------------

        self.timer = self.create_timer(1, self.timer_callback)

    #=========================================================

    def timer_callback(self):

        # Motor Temperature:---------------------------------

        temp_msg = Float32()
        temp_msg.data = self.motor_temp

        self.get_logger().info(f"motor temp = {temp_msg.data}")

        self.temp_pub.publish(temp_msg)
        self.motor_temp += 0.5

        # Joint States:--------------------------------------

        joint_msg = JointState()
        joint_msg.name = self.joint_names

        self.current_angles[0] = sin(self.t)
        self.current_angles[1] = 0.5 * sin(self.t)
        self.current_angles[2] = 0.8 * sin(self.t)

        joint_msg.position = self.current_angles

        joint_msg.header.stamp = self.get_clock().now().to_msg()

        self.get_logger().info(f"current angles = {self.current_angles}")

        self.joint_pub.publish(joint_msg)
        self.t += 0.2


#************************************************************

def main():
    rclpy.init()
    node = Publisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()