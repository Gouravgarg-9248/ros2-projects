#!/usr/bin/env python3


# Server

from rob_arm_interface.srv import ValidatePose

import rclpy
from rclpy.node import Node


class ServiceNode(Node):

    def __init__(self):
        super().__init__('pose_validator')

        print("Server Started...")

        self.service = self.create_service(ValidatePose, '/validate_target_pose', self.function)        

    def function(self, request:ValidatePose.Request, response:ValidatePose.Response):

        self.get_logger().info(f"Client request received. Angles = {request.target_angles}")

        # Check1 - checking 3 joints angle:
        if not len(request.target_angles) == 3:
            response.is_valid = False
            response.message = "Error: Expected 3 joint angles"

        # Check2 - Safe angle limits:
        else: 
            for i in range(len(request.target_angles)):
                if abs(request.target_angles[i]) >= 2.0:
                    response.is_valid = False
                    response.message = f"Rejected: Joint{i+1} angle {request.target_angles[i]} exceeds safe limit (-2.0 to 2.0 rad)"
                    break

                else:
                    response.is_valid = True
                    response.message = f"Approved: Pose '{request.pose_name}' is safe to execute."
        
        return response


def main():
    rclpy.init()

    node = ServiceNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
