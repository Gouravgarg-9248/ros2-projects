from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package= 'rob_arm_control',
            executable= 'arm_controller',
            output= 'screen'
        ),

        Node(
            package= 'rob_arm_control',
            executable= 'server',
            output= 'screen'
        ),

        Node(
            package= 'rob_arm_control',
            executable= 'safety_monitor',
            output= 'screen'
        ),

    ])