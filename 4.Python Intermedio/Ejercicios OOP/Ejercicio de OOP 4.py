class Human:
	def __init__(self, head, torso, right_leg, left_leg):
		self.head = head
		self.torso = torso
		self.right_leg = right_leg
		self.left_leg = left_leg

class Head:
	def __init__(self):
		pass

class Torso:
	def __init__(self, right_arm, left_arm):
		self.right_arm = right_arm
		self.left_arm = left_arm
		
class Hand:
	def __init__(self):
		pass

class Arm:
	def __init__(self, hand):
		self.hand = hand

class Leg:
	def __init__(self, foot):
		self.foot = foot

class Feet:
	def __init__(self):
		pass



right_hand = Hand()
left_hand = Hand()
right_arm = Arm(right_hand)
left_arm = Arm(left_hand)
torso = Torso(right_arm,left_arm)
head = Head()
right_foot = Feet()
left_foot = Feet()
right_leg = Leg(right_foot)
left_leg = Leg(left_foot)
human = Human(head,torso,right_leg,left_leg)
