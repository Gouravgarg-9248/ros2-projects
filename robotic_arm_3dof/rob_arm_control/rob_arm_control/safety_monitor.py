#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from sensor_msgs.msg import JointState

class Subscriber(Node):
    def __init__(self):
        super().__init__("safety_monitor")

        self.temp_sub = self.create_subscription(Float32, "/motor_temperature", self.temp_func , 10)

        self.joint_sub = self.create_subscription(JointState, "/jointstate", self.joint_func , 10)

    
    def temp_func(self, msg):
            pass

    def joint_func(self, msg):
            pass



def main(args = None):
    rclpy.init(args = args)
    node = Subscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()


