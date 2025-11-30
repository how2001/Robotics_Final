#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, NavigationResult
import math

GOAL_X = 2.0
GOAL_Y = 1.5
GOAL_YAW = 0.0


class GoToPoint(Node):
    def __init__(self):
        super().__init__('go_to_point')
        self.navigator = BasicNavigator()

        self.get_logger().info("Wait Nav2 activate…")
        self.navigator.waitUntilNav2Active()
        self.get_logger().info("Nav2 activated！Start navigating")

        self.go_to_goal(GOAL_X, GOAL_Y, GOAL_YAW)

    def go_to_goal(self, x, y, yaw):
        goal = PoseStamped()
        goal.header.frame_id = 'map'
        goal.header.stamp = self.navigator.get_clock().now().to_msg()

        goal.pose.position.x = float(x)
        goal.pose.position.y = float(y)

        goal.pose.orientation.z = math.sin(yaw / 2.0)
        goal.pose.orientation.w = math.cos(yaw / 2.0)

        self.get_logger().info(f"Go to goal: x={x}, y={y}, yaw={yaw}")

        self.navigator.goToPose(goal)

        while not self.navigator.isTaskComplete():
            fb = self.navigator.getFeedback()
            if fb:
                self.get_logger().info(
                    f"remaining diatance {fb.distance_remaining:.2f} 公尺"
                )

        result = self.navigator.getResult()

        if result == NavigationResult.SUCCEEDED:
            self.get_logger().info("Success to goal！")
        else:
            self.get_logger().warn("Navigate fail， Nav2 auto recovery")


def main(args=None):
    rclpy.init(args=args)
    node = GoToPoint()
    rclpy.spin(node)


if __name__ == "__main__":
    main()
