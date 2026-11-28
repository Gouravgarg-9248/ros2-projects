#!/usr/bin/env python3


# Publisher Node 
# action-server

import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer

from std_msgs.msg import Float32
from sensor_msgs.msg import JointState

from rob_arm_interface.action import MoveArm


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
        
        self.joint_pub = self.create_publisher(JointState, "/joint_states", 10)

        # Timer:---------------------------------------------

        self.timer = self.create_timer(1, self.timer_callback)

        # Action Server:-------------------------------------

        self.target_angles = [0.0 ,0.0, 0.0]
        self.is_moving = False
        self.active_goal = None

        self.action_server = ActionServer(self, MoveArm, "/move_arm_to_pose", self.action_callback)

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
        joint_msg.position = self.current_angles

        joint_msg.header.stamp = self.get_clock().now().to_msg()

        self.get_logger().info(f"current angles = {self.current_angles}")

        if self.is_moving:
            for i in range(3):
                pass

        self.joint_pub.publish(joint_msg)

    
    #=========================================================

    def action_callback(self, goal_handle):
        target_angles = list(goal_handle.request.target_angles)
        self.active_goal = goal_handle
        self.is_moving = True

        while self.is_moving:
            rclpy.spin_once(self, timeout_sec=0.1)

        goal_handle.succeed()

        result = MoveArm.Result()
        result.success = True
        result.final_message = "Target Reached!"

        return result



#************************************************************

def main():
    rclpy.init()
    node = Publisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()