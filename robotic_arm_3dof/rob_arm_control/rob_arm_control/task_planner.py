#!/usr/bin/env python3


# Client
# Action Client

from rob_arm_interface.srv import ValidatePose
from rob_arm_interface.action import MoveArm

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient



class ClientNode(Node):
    def __init__(self):
        super().__init__("task_planner")

        self.client = self.create_client(ValidatePose, '/validate_target_pose')

        while not self.client.wait_for_service(1.0):
            self.get_logger().info("Waiting for the server...")

        self.request = ValidatePose.Request()

        # Action client:

        self.action_client = ActionClient(self, MoveArm, "/move_arm_to_pose")
        while not self.action_client.wait_for_server(1.0):
                    self.get_logger().info("Waiting for the server...")



    def send_pose_request(self):
        self.angles = []

        self.request.pose_name = input("Enter name of pose: ") 

        angle_values = input("Enter 3 joint angles (space-separated): ")
        for x in angle_values.split():
            try: 
                self.angles.append(float(x))
            except ValueError:
                print("ValueError...")

        self.request.target_angles = self.angles

        # Gripper command:
        raw_gripper_cmd = input("Enter gripper command (OPEN/CLOSE): ").strip().lower()

        if raw_gripper_cmd in ['o', 'open']:
            self.gripper_cmd = "OPEN"
        elif raw_gripper_cmd in ['c', 'close']:
            self.gripper_cmd = "CLOSE"
        else:
            self.get_logger().warn("Unknown gripper input! Defaulting to OPEN.")
            self.gripper_cmd = "OPEN"


        print("Requesting to server...")

        return self.client.call_async(self.request)


    def feedback_callback(self, feedback_msg):
        fb: MoveArm.Feedback = feedback_msg.feedback
        angle = []
        for a in fb.current_angles:
            val = round(a,2)
            angle.append(val)

        self.get_logger().info(f"Progress: {fb.progress_percent:.1f}% | Angles: {angle}.")
    
    def action_func(self):
        goal = MoveArm.Goal()
        goal.target_angles = self.angles
        goal.gripper_command = self.gripper_cmd

        return self.action_client.send_goal_async(goal, self.feedback_callback)



def main(args = None):
    rclpy.init(args = args)

    node = ClientNode()
    future = node.send_pose_request()
    rclpy.spin_until_future_complete(node, future)

    response = future.result()
    print(f"Server response : {response.message}")

    # Action...
    if response.is_valid is False:
        node.get_logger().info("Can't move!")

    else:
        goal_future = node.action_func()
        rclpy.spin_until_future_complete(node, goal_future)

        goal_handle = goal_future.result()

        if not goal_handle.accepted:
            node.get_logger().info("Goal rejected by controller!")

        else:
             node.get_logger().info("Goal accepted! Moving arm...")
             result_future = goal_handle.get_result_async()
             rclpy.spin_until_future_complete(node, result_future)

             result = result_future.result().result
             node.get_logger().info(f"Final Result: {result.final_message}")
        


    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()