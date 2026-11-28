#!/usr/bin/env python3


# Client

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

    def send_pose_request(self):
        self.request.pose_name = input("Enter name of pose: ") 

        angles = []
        angle_values = input("Enter 3 joint angles (space-separated): ")
        for x in angle_values.split():
            try: 
                angles.append(float(x))
            except ValueError:
                print("ValueError...")

        self.request.target_angles = angles

        print("Requesting to server...")

        return self.client.call_async(self.request)




def main(args = None):
    rclpy.init(args = args)

    node = ClientNode()

    future = node.send_pose_request()

    rclpy.spin_until_future_complete(node, future)

    response = future.result()

    print(f"Server response : {response.message}")

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()