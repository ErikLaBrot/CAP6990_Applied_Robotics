from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
	return LaunchDescription([
		Node(
			package = 'assignment_1',
			namespace = '',
			executable = 'random_publisher'),

		Node(
			package = 'assignment_1',
			namespace = '',
			executable = 'averaging_node')
		])