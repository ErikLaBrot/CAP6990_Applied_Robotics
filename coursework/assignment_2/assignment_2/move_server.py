import rclpy

from rclpy.action import ActionServer
from rclpy.node import Node


pose_topic = '/gazebo/world_pose'
vel_topic = '/cmd_vel'


class PositionController:
	def __init__(self, node):
		self.node = node
		self.pos_x = 0.0
		self.pos_y = 0.0
		self.goal_reached = False

		#self.vel_pub = self.create_publisher(Twist, vel_topic, 1)
		#self.pose_sub = self.create_subscriber(Pose, pose_topic, self.pose_cb, 1)

	def pose_cb(self, pose):

	def calculate_control_input(self):

	def publish_control_input(self):

	def run_until_goal(self, goal):
		'''
		If (goal reachable)
			While (not goal, or within radius of error)
				calculate control input(Simple Proportional controller)
				publish twist
		'''
		return True 

class MoveServer(Node):

	def __init__(self):
		super().__init__('move_server')

		self.move_server = ActionServer(self, MoveToGoal, 'move_to_goal', self.execute_callback) 
		self.pos_control = PositionController(self)
	
	def execute_callback(self, goal):
		result = self.pos_control.run_until_goal(goal)

		return result

def main(args=None):
	rclpy.init(args=args)

	move_server = MoveServer()

	rclpy.spin(action_server)


if __name__ == 'main':
	main()