#include <rclcpp/rclcpp.hpp>
#include <moveit/move_group_interface/move_group_interface.h>
#include <moveit/planning_scene_interface/planning_scene_interface.h>
#include <moveit/planning_interface/planning_interface.h>
#include <moveit_msgs/msg/display_trajectory.hpp>
#include <chrono>
#include <memory>
#include <vector>

using namespace std::chrono_literals;

class SimpleMoveItInterface : public rclcpp::Node
{
public:
    SimpleMoveItInterface()
    : Node("simple_moveit_interface",
           rclcpp::NodeOptions().automatically_declare_parameters_from_overrides(true))
    {
        RCLCPP_INFO(get_logger(), "SimpleMoveItInterface Node initialized.");
    }

    void move_robot(
        std::shared_ptr<moveit::planning_interface::MoveGroupInterface> arm_group,
        std::shared_ptr<moveit::planning_interface::MoveGroupInterface> gripper_group)
    {
        RCLCPP_INFO(get_logger(), "Planning robot motion...");

        std::vector<double> arm_joint_goal = {1.57, 1.0, 1.0};
        std::vector<double> gripper_joint_goal = {-0.7, 0.7};

        bool arm_ok = arm_group->setJointValueTarget(arm_joint_goal);
        bool gripper_ok = gripper_group->setJointValueTarget(gripper_joint_goal);

        if (!arm_ok || !gripper_ok)
        {
            RCLCPP_WARN(get_logger(), "One or more joint targets are out of bounds.");
            return;
        }

        moveit::planning_interface::MoveGroupInterface::Plan arm_plan;
        moveit::planning_interface::MoveGroupInterface::Plan gripper_plan;

        auto arm_success = (arm_group->plan(arm_plan) == moveit::core::MoveItErrorCode::SUCCESS);
        auto gripper_success = (gripper_group->plan(gripper_plan) == moveit::core::MoveItErrorCode::SUCCESS);

        if (arm_success && gripper_success)
        {
            RCLCPP_INFO(get_logger(), "Planning successful. Executing motion...");
            arm_group->execute(arm_plan);
            gripper_group->execute(gripper_plan);
            RCLCPP_INFO(get_logger(), "Motion execution complete.");
        }
        else
        {
            RCLCPP_ERROR(get_logger(), "Planning failed for arm or gripper.");
        }
    }
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);

    // ✅ Create node first
    auto node = std::make_shared<SimpleMoveItInterface>();
    rclcpp::executors::MultiThreadedExecutor executor;
    executor.add_node(node);

    // ✅ Then create MoveGroupInterfaces after node exists
    std::shared_ptr<moveit::planning_interface::MoveGroupInterface> arm_group;
    std::shared_ptr<moveit::planning_interface::MoveGroupInterface> gripper_group;

    try
    {
        arm_group = std::make_shared<moveit::planning_interface::MoveGroupInterface>(node, "arm");
        gripper_group = std::make_shared<moveit::planning_interface::MoveGroupInterface>(node, "gripper");
    }
    catch (const std::exception &e)
    {
        RCLCPP_FATAL(node->get_logger(), "Failed to initialize MoveGroupInterface: %s", e.what());
        rclcpp::shutdown();
        return 1;
    }

    rclcpp::sleep_for(2s);
    node->move_robot(arm_group, gripper_group);

    executor.spin();
    rclcpp::shutdown();
    return 0;
}
