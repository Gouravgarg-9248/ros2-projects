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

        self.timer = self.create_timer(0.5, self.timer_callback)

        # Action Server:-------------------------------------

        self.target_angles = [0.0 ,0.0, 0.0]
        self.is_moving = False
        self.active_goal = None
        self.initial_gap = 0.0
        self.gripper_state = "OPEN"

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
        
        feedback = MoveArm.Feedback()

        if self.is_moving:
            for i in range(3):
                diff = self.target_angles[i] - self.current_angles[i]

                if abs(diff) > 0.2:
                    if diff > 0:
                        self.current_angles[i] += 0.2
                    else:
                        self.current_angles[i] -= 0.2

                elif abs(diff) <= 0.2:
                    self.current_angles[i] = self.target_angles[i]

            if self.current_angles == self.target_angles:
                self.is_moving = False

            feedback.current_angles = list(self.current_angles)

            remaining_gap = (
                abs(self.target_angles[0] - self.current_angles[0]) +
                abs(self.target_angles[1] - self.current_angles[1]) +
                abs(self.target_angles[2] - self.current_angles[2])
                )

            if self.initial_gap == 0.0:
                feedback.progress_percent = 100.0
            else:
                feedback.progress_percent = ((self.initial_gap - remaining_gap)/self.initial_gap) * 100.0

            self.active_goal.publish_feedback(feedback)
        
        joint_msg.position = list(self.current_angles)
        joint_msg.header.stamp = self.get_clock().now().to_msg()
        self.get_logger().info(f"current angles = {self.current_angles}")
        self.joint_pub.publish(joint_msg)

    
    #=========================================================

    def action_callback(self, goal_handle):
        self.target_angles = list(goal_handle.request.target_angles)
        self.initial_gap = (
            abs(self.target_angles[0] - self.current_angles[0]) +
            abs(self.target_angles[1] - self.current_angles[1]) +
            abs(self.target_angles[2] - self.current_angles[2])
            )
        self.active_goal = goal_handle
        self.is_moving = True

        while self.is_moving:
            rclpy.spin_once(self, timeout_sec=0.1)

        self.gripper_state = goal_handle.request.gripper_command
        self.get_logger().info(f"Gripper action executed -> State is now: {self.gripper_state}")

        goal_handle.succeed()

        result = MoveArm.Result()
        result.success = True
        result.final_message = f"Reached target pose & Gripper is {self.gripper_state}"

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