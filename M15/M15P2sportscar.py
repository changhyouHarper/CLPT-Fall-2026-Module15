# Module 15, Problem 2 

# Import the M15P2car class 
from M15P2car import M15P2car 

# Declare M15P2sportscar class derived from M15P2car class 
class M15P2sportscar(M15P2car):

	# Create initializer method 
	def __init__(self, make, model, sticker_price):
		super().__init__(make, model, sticker_price)

	# Create method for SportWheels 
	def get_sport_wheels(self, option):

		if (option == "Y"):
			return 1000
		return 0

	# Create method for SportEngine 
	def get_sport_engine(self, option):

		if (option == "Y"):
			return 3000
		return 0 

	# Create method for SportInterior 
	def get_sport_interior(self, option):

		if (option == "Y"):
			return 2000
		return 0 

	# Calculate and return updated price 
	def updated_price(self, wheels, engine, interior):
		return (self.get_discount_price()
					+ self.get_sport_wheels(wheels)
					+ self.get_sport_engine(engine)
					+ self.get_sport_interior(interior))

