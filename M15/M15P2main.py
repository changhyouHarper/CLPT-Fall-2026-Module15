# Module 15, Problem 2 

# Import the M15P2car class 
from M15P2car import M15P2car
# Import the M15P2sportscar class 
from M15P2sportscar import M15P2sportscar

# Create 2 car objects
car_1 = M15P2car('Toyota', 'RAV4', 35000)
car_2 = M15P2car('Honda', 'CRV', 38000)

# Create 2 sports car objects 
sportscar_1 = M15P2sportscar('Lamborghini', 'Aventador SVJ', 200000)
sportscar_2 = M15P2sportscar('Bugatti', 'Chiron Pur Sport', 250000)

# Display car 1's make
print(f"\nMake: {car_1.get_make()}")
# Display car 1's model
print(f"Model: {car_1.get_model()}")
# Display car 1's sticker price
print(f"Sticker Price: ${car_1.get_sticker_price():,.2f}")
# Display car1's discount price 
print(f"Discount Price: ${car_1.get_discount_price():,.2f}")

# Display car 2's make
print(f"\nMake: {car_2.get_make()}")
# Display car 2's model
print(f"Model: {car_2.get_model()}")
# Display car 2's sticker price
print(f"Sticker Price: ${car_2.get_sticker_price():,.2f}")
# Display car 2's discount price 
print(f"Discount Price: ${car_2.get_discount_price():,.2f}")

# Display sports car 1's make
print(f"\nMake: {sportscar_1.get_make()}")
# Display sports car 1's model
print(f"Model: {sportscar_1.get_model()}")
# Display sports car 1's sticker price
print(f"Sticker Price: ${sportscar_1.get_sticker_price():,.2f}")
# Display sports car 1's discount price 
print(f"Discount Price: ${sportscar_1.get_discount_price():,.2f}")

# Test first four combinations of Sportcar options
# Split possible combinations across both cars 
print("\nSportcar 1 Option Combinations:")

# Cover first 4 combinations 
combinations_1 = [
    ("N", "N", "N"),
    ("Y", "N", "N"),
    ("N", "Y", "N"),
    ("N", "N", "Y")
]

# Create for loop to iterate through possible options 
for wheels, engine, interior in combinations_1:
    print(f"\nWheels: {wheels} | Engine: {engine} | Interior: {interior}")
    print(f"Updated Price: ${sportscar_1.updated_price(wheels, engine, interior):,.2f}")

# Display sports car 2's make
print(f"\nMake: {sportscar_2.get_make()}")
# Display sports car 2's model
print(f"Email Address: {sportscar_2.get_model()}")
# Display sports car 2's sticker price
print(f"Sticker Price: ${sportscar_2.get_sticker_price():,.2f}")
# Display sports car 2's discount price 
print(f"Discount Price: ${sportscar_2.get_discount_price():,.2f}")

# Test remaining four combinations of Sportcar options
print("\nSportcar 2 Option Combinations:")

# Remaining 4 combinations 
combinations_2 = [
    ("Y", "Y", "N"),
    ("Y", "N", "Y"),
    ("N", "Y", "Y"),
    ("Y", "Y", "Y")
]

for wheels, engine, interior in combinations_2:
    print(f"\nWheels: {wheels} | Engine: {engine} | Interior: {interior}")
    print(f"Updated Price: ${sportscar_2.updated_price(wheels, engine, interior):,.2f}\n")

