# Module 15, Problem 2 

# Define a Car class 
class M15P2car: 

	# Create the initialzer method for the car object 
	def __init__(self, make, model, sticker_price):
		self.make = make
		self.model = model
		self.sticker_price = sticker_price

	# Create getter methods 
	def get_make(self):
		return self.make 

	def get_model(self):
		return self.model 

	def get_sticker_price(self):
		return self.sticker_price

	def get_discount_price(self):
		return self.sticker_price * .90

