from setuptools import find_packages, setup

package_name = 'rob_arm_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/arm.launch.py', 'launch/arm_rviz.launch.py']),
        ('share/' + package_name + '/urdf', ['urdf/arm_3dof.urdf']),
        ('share/' + package_name + '/rviz', ['rviz/arm_view.rviz']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gourav',
    maintainer_email='ggarg99999@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "arm_controller = rob_arm_control.arm_controller:main",
            "safety_monitor = rob_arm_control.safety_monitor:main",
            "server = rob_arm_control.pose_validator:main",
            "client = rob_arm_control.task_planner:main",
        ],
    },
)
