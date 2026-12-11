# CAP6990 Assignment 1

CAP6990 Assignment 1 is a ROS2 package that is comprised of two nodes. One node is a publisher that creates random data and publishes to a ROS Topic. The other node consists of a publisher, subscriber, and low pass filter. The subscriber listens for data, created by the random data publisher, passes this data through the low pass filter, then publishes the averaged data to a ROS Topic.

## Prerequisites
[ROS2 Jazzy](https://docs.ros.org/en/jazzy/Installation.html)

## Installation

Create a functioning ROS2 Workspace by following the ROS2 documentation found [here](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-A-Workspace/Creating-A-Workspace.html)

Unzip the package into your ROS2 Workspace /src folder

Navigate to the root of your workspace and build your workspace using 

```bash
colcon build
```

## Usage
Ensure that ROS2 is on your path by [editing your .bashrc](https://docs.ros.org/en/galactic/Tutorials/Beginner-CLI-Tools/Configuring-ROS2-Environment.html) or by running the following in a terminal:
```bash
source /opt/ros/jazzy/setup.bash
source (your_ros2_ws)/install/setup.bash
```
Then, the ROS nodes can be started by running the following in a terminal:
```bash
ros2 launch assignment_1 assignment_1.launch.py
```
Output from the nodes can be viewed by running the following commands in another terminal, ensuring ros is sourced there as well:
```bash
ros2 topic echo /random_data
ros2 topic echo /filtered_data
```
