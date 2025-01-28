""" random_publisher for CAP6990 Applied Robotics Assignment_1

Author: Erik C. LaBrot
Email: ecb25@students.uwf.edu
Date: 1/21/2025

This module defines a ros node that generates and publishes random data of 
integer type to a topic. This is accomplished using the standard random
library.
"""

import rclpy
import random

from rclpy.node import Node
from std_msgs.msg import Int8	


class RandomPublisher(Node):
	"""
	Class generates and publishes random data on randomData topic

	Attributes:
		publisher (ROS publisher): Publisher for random data
		timer (ROS timer): Timer for ros timer callback

	Methods:
		timer_callback():
			ROS timer callback, publishes random int on specified topic 
	"""
	def __init__(self, node_name, pub_topic, rate):
		"""
		Initializes RandomPublisher class
	
		Parameters:
			node_name (str): The name of the node
			pub_topic (str): The name of the publisher topic
			rate (int): Timer interval in seconds
		"""
		super().__init__(node_name)
		self.publisher = self.create_publisher(Int8, pub_topic, 1)
		self.timer = self.create_timer(rate, self.timer_callback)


	def timer_callback(self):
		""" ROS timer callback, publishes random int on specified topic """
		msg = Int8()
		msg.data = random.randint(0,100)
		self.publisher.publish(msg)


def main(args=None):
	"""
	Constructs and spins ros node
	"""
	rclpy.init(args=args)

	node_name = 'random_pub'
	pub_topic = 'random_data'
	rate = 0.5

	node = RandomPublisher(node_name, pub_topic, rate)

	rclpy.spin(node)
	node.destroy_node()
	rclpy.shutdown()

if __name__ == '__main__':
	main()