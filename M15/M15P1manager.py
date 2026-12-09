# Module 15, Problem 1 

# Import Employee class 
from M15P1employee import M15P1employee

# Define Manager class derived from Employee class 
class M15P1manager(M15P1employee):

	# Initializer method to instantiate Manager object 
	def __init__(self, first, last, pay):
		super().__init__(first, last, pay)

	# Create method to calculate long term bonus 
	def long_term_bonus(self):
		return self.pay * .40

