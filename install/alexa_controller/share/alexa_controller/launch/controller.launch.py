from launch import LaunchDescription
from launch_ros.actions import Node
import os
from launch_ros.parameter_descriptions import ParameterValue
from launch.substitutions import Command
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Load robot description from xacro
    robot_description = ParameterValue(
        Command([
            "xacro ",
            os.path.join(
                get_package_share_directory("alexa_description"),
                "urdf",
                "kr210.urdf.xacro"
            )
        ]),
        value_type=str
    )

    # Robot State Publisher
    robot_state_publish = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[
            {"robot_description": robot_description},
            {"use_sim_time": True}  # Use Gazebo's clock
        ]
    )

    # ros2_control_node (this is the controller_manager)
   

    # Controller spawners
    joint_state_broadcaster_spawn = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"],
    )

    arm_controller_spawn = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["arm_controller" ],
    )

    gripper_control_spawn = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["gripper_controller"],
    )

    return LaunchDescription([
        robot_state_publish,
                     # Start controller manager
        joint_state_broadcaster_spawn,
        arm_controller_spawn,
        gripper_control_spawn,
    ])