#!/usr/bin/env python3
import rclpy
from rclpy.node import Node 

class MyNode(Node):

    def __init__(self):
        # Fixed: Added missing underscores to __init__
        super().__init__("first_node")
        self.get_logger().info("ROS2")

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown()

# Fixed: Added space after 'if', added colon, and indented main()
if __name__ == '__main__':
    main()