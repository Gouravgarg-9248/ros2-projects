from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    urdf_path = '/home/gourav/ros2_projects_ws/src/robotic_arm_3dof/rob_arm_control/urdf/arm_3dof.urdf'
    rviz_path = '/home/gourav/ros2_projects_ws/src/robotic_arm_3dof/rob_arm_control/rviz/arm_view.rviz'

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            arguments=[urdf_path],
            output='screen'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_path],
            output='screen'
        ),
        Node(
            package='rob_arm_control',
            executable='arm_controller',
            output='screen'
        ),
        Node(
            package='rob_arm_control',
            executable='server',
            output='screen'
        ),
        Node(
            package='rob_arm_control',
            executable='safety_monitor',
            output='screen'
        ),
    ])
