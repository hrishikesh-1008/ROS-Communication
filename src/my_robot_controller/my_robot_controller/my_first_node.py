'''#!/usr/bin/env python3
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

    # this is for the single line string and also it print once

'''


#!/usr/bin/env python3
import rclpy
from rclpy.node import Node 

class MyNode(Node):

    def __init__(self):
        # Fixed: Added missing underscores to __init__
        super().__init__("first_node")
        self.counter_ = 0
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("Hello" + str(self.counter_))
        self.counter_ += 1

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown()

# Fixed: Added space after 'if', added colon, and indented main()
if __name__ == '__main__':
    main()



'''#!/usr/bin/env python3
# This is a shebang line. It tells the Linux operating system to run this script using Python 3.

import rclpy
# Imports the main ROS2 Python client library so we can use ROS2 functionalities.

from rclpy.node import Node 
# Imports the standard 'Node' class from ROS2, which our custom class will inherit from.

class MyNode(Node):
# Defines a new class named 'MyNode' that inherits all properties and methods from the ROS2 'Node' class.

    def __init__(self):
    # This is the constructor method. It runs automatically whenever a new instance of this class is created.

        super().__init__("first_node")
        # Calls the parent class (Node) constructor to initialize the node and name it "first_node" in the ROS2 graph.

        self.get_logger().info("ROS2 node has been started.")
        # Prints an informational log message to the terminal screen indicating the node successfully booted up.

        self.counter_ = 0
        # Initializes a custom class variable (attribute) called counter_ and sets its starting value to 0.

        self.create_timer(1.0, self.timer_callback)
        # Creates a ROS2 timer that triggers every 1.0 second, calling the function 'self.timer_callback' each time.

    def timer_callback(self):
    # Defines the callback function that will execute repeatedly every time the 1-second timer fires.

        self.get_logger().info("Hello " + str(self.counter_))
        # Prints a log message combining the string "Hello " with the current value of the counter converted to a string.

        self.counter_ += 1
        # Increments the value of counter_ by 1 so it increases sequentially the next time the timer runs.

def main(args=None):
# Defines the main entry function where the execution of the entire script begins when triggered by the system.

    rclpy.init(args=args)
    # Initializes the ROS2 communications for this specific script process.

    node = MyNode()
    # Instantiates (creates) an object of our custom 'MyNode' class, which runs its __init__ constructor.

    rclpy.spin(node)
    # Puts the node in an infinite loop, keeping it alive to process callbacks (like our timer) until paused or stopped.

    rclpy.shutdown()
    # Cleanly shuts down ROS2 communications and releases resources once the node stops spinning (e.g., when you press Ctrl+C).

if __name__ == '__main__':
# A standard Python check to see if this file is being run directly as the main program (rather than being imported elsewhere).

    main()
    # Calls the main() function defined above to actually kick off and run your node code.'''