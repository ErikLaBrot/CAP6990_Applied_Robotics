""" averaging_node for CAP6990 Applied Robotics Assignment_1

Author: Erik C. LaBrot
Email: ecb25@students.uwf.edu
Date: 1/21/2025

This module defines a low pass filter and a ros node.The ros node subscribes
to a topic, passing this data to the low pass filter on receipt.
Then, the low pass filter averages the last n terms, in the case of the
assignment, 10, and the ros node publishes this smoothed data to a topic. 
"""

import rclpy

from rclpy.node import Node
from std_msgs.msg import Int8
from std_msgs.msg import Float32
from queue import Queue


class LowPassFilter:
    """
    A class that performs Low Pass Filtering on input data
        
    Attributes:
        length (int): Number of terms in rolling buffer
        sum (int): Rolling buffer sum
        filter_queue (Queue): Buffer to hold LPF data

    Methods:
        calculate(data):
            Calculates the average of the last queue length terms provided to 
            the filter
    """
    def __init__(self, length):
        """ 
        Initializes lowPassFilter class with provided smoothing factor
        
        Params:
            length (int): Size of the Queue
        """
        self.length = length
        self.sum = 0
        self.filter_queue = Queue(maxsize = length)


    def calculate(self, data):
        """ 
        Calculates the average of the last queue length terms provided to 
        the filter

        Parameters:
            data (int): Latest input to the filter
        """
        #Compute average of last length terms
        if self.filter_queue.full():
            self.sum -= self.filter_queue.get()
            self.sum += data
            self.filter_queue.put(data)
        #If length terms haven't been received, compute average anyways
        else:
            self.sum += data
            self.filter_queue.put(data)
            
        avg = self.sum / self.filter_queue.qsize()
        return avg


class AveragingNode(Node):
    """
    A class that subscribes to random data, smooths it, then publishes it through ROS

    Attributes:
        publisher (ROS publisher): Publisher for smoothed data
        subscriber (ROS subscriber): Subscriber for random data
        LPF (LowPassFilter): Low Pass Filter for random data

    Methods:
        listener_callback(msg):
            ROS listener callback, publishes low pass filtered data on receipt
    """
    def __init__(self, filter_length, node_name, pub_topic, sub_topic):
        """
        Initializes the ros node class for the low pass filter
        
        Parameters: 
            filter_length (int): Number of terms for LPF to smooth over
            node_name (str): ROS Node name
            pub_topic (str): Topic to publish filtered data to
            sub_topic (str): Topic to subscribe to random data from
        """
        super().__init__(node_name)
        self.publisher = self.create_publisher(Float32, pub_topic, 1)
        self.subscriber = self.create_subscription(Int8, sub_topic, self.listener_callback, 1)
        self.subscriber 
        self.LPF = LowPassFilter(filter_length)

    def listener_callback(self, msg):
        """ ROS listener callback, publishes low pass filtered data on receipt
            
            Parameters:
                msg (std_msgs/msgs/Int8): data from subscribed ros topic
        """
        smoothed_data = Float32()
        smoothed_data.data = self.LPF.calculate(msg.data)
        self.publisher.publish(smoothed_data)


def main(args=None):
    """
    Constructs and spins ros node
    """
    rclpy.init(args=args)

    filter_length = 10
    sub_topic = 'random_data'
    pub_topic = 'filtered_data'
    node_name = 'averaging_node'

    node = AveragingNode(filter_length, node_name, pub_topic, sub_topic)

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
