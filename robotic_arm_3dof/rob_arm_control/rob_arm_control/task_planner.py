#!/usr/bin/env python3



import sys

from rob_arm_interface.srv import ValidatePose

import rclpy
from rclpy.node import Node



class ClientNode(Node):
    def __init__(self):
        super().__init__("task_planner")

        self.client = self.create_client(ValidatePose, '/validate_target_pose')

        while not self.client.wait_for_service(1.0):
            self.get_logger().info("Waiting for the server...")

        self.request = ValidatePose.Request()

    def send_pose_request(self, pose_name = "pose", angle1 = 0.0, angle2 = 0.0, angle3 = 0.0):
        self.request.pose_name = pose_name
        self.request.target_angles = [angle1, angle2, angle3]

        return self.client.call_async(self.request)




def main(args = None):
    rclpy.init(args = args)

    node = ClientNode()

    future = node.send_pose_request(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]))

    rclpy.spin_until_future_complete(node, future)

    response = future.result()

    print(f"response : {response.message}")

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()