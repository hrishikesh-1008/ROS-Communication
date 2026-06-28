# ROS 2 Closed-Loop Turtle Controller

A closed-loop control system implemented in ROS 2 (Python) using the `turtlesim` package. This node subscribes to the turtle's real-time pose, processes its boundary coordinates, and publishes velocity commands to keep the turtle within a safe bounding box, creating a reactive, automated loop.

## 🚀 Features
* **Closed-Loop Feedback:** Dynamically reads robot state data to calculate real-time actuator outputs.
* **Boundary Safeguards:** Automated collision-avoidance logic that detects when the robot approaches the simulator walls.
* **Responsive Control:** Uses customized linear and angular speed overrides to turn the turtle safely away from obstacles.

## 📊 Node Architecture
The data pipeline between the nodes and topics can be visualized as follows:

* **`/turtle1/pose` (Topic)** → Sends $(x, y)$ coordinates to the controller.
* **`/turtle_controller` (Our Custom Node)** → Processes feedback and decides velocity.
* **`/turtle1/cmd_vel` (Topic)** → Receives the generated velocity commands.
* **`/turtlesim` (Node)** → Executes the motion on the screen.

## 🛠️ Installation & Setup

### Prerequisites
* ROS 2 (Humble / Iron / Jazzy)
* Python 3
* `turtlesim` package

### Build the Package
Clone this repository into your ROS 2 workspace (`colcon_ws/src`), then build it:

```bash
cd ~/colcon_ws
colcon build --packages-select my_robot_controller
source install/setup.bash
