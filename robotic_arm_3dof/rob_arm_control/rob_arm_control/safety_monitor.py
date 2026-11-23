#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from sensor_msgs.msg import JointState

#************************************************************


class Subscriber(Node):
    def __init__(self):
        super().__init__("safety_monitor")

        # Motor Temperature:

        self.temp_sub = self.create_subscription(Float32, "/motor_temperature", self.temp_func , 10)

        # Joint States:

        self.joint_sub = self.create_subscription(JointState, "/joint_states", self.joint_func , 10)

    
    def temp_func(self, msg):
            self.get_logger().info(f"motor temp = {msg.data}")
            if float(msg.data) > 45.0:
                 self.get_logger().warn(f"warning: Motor Overheating")

    def joint_func(self, msg):
            
            self.get_logger().info(f"joint names = {msg.name}")
            self.get_logger().info(f"joint angles = {msg.position}")

            for name, angle in zip(msg.name, msg.position):
                if abs(angle) > 0.85:
                    self.get_logger().warn(f"Warning: {name} exceeded safe angle limit ({angle:.2f} rad)!")


#************************************************************

def main(args = None):
    rclpy.init(args = args)
    node = Subscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()


