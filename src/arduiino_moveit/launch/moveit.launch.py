from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from moveit_configs_utils import MoveItConfigsBuilder
import os
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node

def generate_launch_description():
    is_sim_arg = DeclareLaunchArgument(
        "is_sim",
        default_value="True"
    )
    is_sim = LaunchConfiguration("is_sim")

    # Get package path
    robot_description_package = get_package_share_directory("alexa_moveit_config")

    # Build MoveIt config
    moveit_config = (
        MoveItConfigsBuilder("alexa_description")
        .robot_description(
            file_path=os.path.join(robot_description_package, "config", "alexa_description.urdf.xacro")
        )
        .robot_description_semantic(
            file_path=os.path.join(robot_description_package, "config", "alexa_description.srdf")
        )
        .trajectory_execution(
            file_path=os.path.join(robot_description_package, "config", "moveit_controllers.yaml")
        )
        .to_moveit_configs()
    )

    # Move group node
    move_group_node = Node(
        package="moveit_ros_move_group",
        executable="move_group",
        output="screen",
        parameters=[moveit_config.to_dict(), {"use_sim_time": is_sim}],
        arguments=["--ros-args", "--log-level", "info"]
    )

    # RViz node
    rviz_config = os.path.join(
        get_package_share_directory("alexa_moveit_config"),
        "config",
        "moveit.rviz"
    )
    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen",
        arguments=["-d", rviz_config],
        parameters=[moveit_config.to_dict(), {"use_sim_time": is_sim}],
    )

    # Robot state publisher node
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[moveit_config.robot_description],
    )

    return LaunchDescription([
        is_sim_arg,
        move_group_node,
        rviz_node,
        robot_state_publisher_node,
    ])