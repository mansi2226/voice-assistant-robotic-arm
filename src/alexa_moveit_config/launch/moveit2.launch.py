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

    # Get package pathrobot_description_package = get_package_share_directory("alexa_moveit_config")

    # Build MoveIt config
    moveit_config = (
        MoveItConfigsBuilder("alexa_description",package_name="alexa_moveit_config")
        .robot_description(
            file_path="config/alexa_description.urdf.xacro"
        )
        .robot_description_semantic(
            file_path="config/alexa_description.srdf"
        )
        .trajectory_execution(
            file_path="config/moveit_controllers.yaml"
        )
        .planning_pipelines(
            pipelines=["ompl","chomp","pilz_industrial_motion_planner"]
        )
        .to_moveit_configs()
    )

    ros2_controller_path = os.path.join(get_package_share_directory("alexa_moveit_config"),"config", "ros2_controllers.yaml",)

    ros2_control_node =Node(package="controller_manager",
                            executable= "ros2_control_node",
                            parameters =[moveit_config.robot_description, ros2_controller_path],
                            output ="screen",)

    # joint_state_broadcaster_spawner =Node(
    #     package ="controller_manager",
    #     executable="spawner",
    #     arguments= ["joint_state_broaadcaster", "--controller-manager", "/controller_manager"],
    #     output ="screen",
    # )

    # arm_controller_spawner =Node(
    #     package ="controller_manager",
    #     executable="spawner",
    #     arguments= ["arm_trajectory_controller", "--controller-manager", "/controller_manager"],
    #     output ="screen",
    # )

    # gripper_controller_spawner =Node(
    #     package ="controller_manager",
    #     executable="spawner",
    #     arguments= ["gripper_action_controller", "--controller-manager", "/controller_manager"],
    #     output ="screen",
    # )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"],
    )

    arm_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["arm_controller" ],
    )

    gripper_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["gripper_controller"],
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
        parameters=[moveit_config.robot_description,
                    moveit_config.robot_description_semantic,
                    moveit_config.joint_limits,
                    moveit_config.robot_description_kinematics],
    )

    # Robot state publisher node
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[moveit_config.robot_description],
    )

    # simple_moveit_interface_node = Node(
    #     package="alexa_cpp_example",
    #     executable="simple_moveit_interface",
    #     output="screen",
    #     parameters=[
    #         moveit_config.robot_description,
    #         moveit_config.robot_description_semantic,
    #         moveit_config.planning_pipelines,
    #         moveit_config.robot_description_kinematics,
    #     ],
    # )


    return LaunchDescription([
        is_sim_arg,
        ros2_control_node,
        joint_state_broadcaster_spawner,
        arm_controller_spawner,
        gripper_controller_spawner,

        move_group_node,
        rviz_node,
        robot_state_publisher_node,
        # simple_moveit_interface_node,
    ])