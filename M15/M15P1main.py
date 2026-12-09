# Module 15, Problem 1 

# Import the M15P1employee class 
from M15P1employee import M15P1employee
# Import the M15P1manager class 
from M15P1manager import M15P1manager 

# Create 2 student objects 
emp_1 = M15P1employee('Charlie', 'You', 100000)
emp_2 = M15P1employee('Michael', 'Smith', 95000)

# Create 2 manager objects
manager_1 = M15P1manager('Jennifer', 'Wang', 125000)
manager_2 = M15P1manager('Sarah', 'Smith', 130000)

# Display employee 1's full name 
print(f"\nEmployee Name: {emp_1.full_name()}")
# Display employee 1's email address 
print(f"Email Address: {emp_1.email}")
# Display employee 1's salary
print(f"Salary: ${emp_1.pay:,.2f}")
# Display employee 1's bonus
print(f"Bonus: ${emp_1.calculate_bonus(0.10):,.2f}")

# Display employee 2's full name 
print(f"\nEmployee Name: {emp_2.full_name()}")
# Display employee 2's email address 
print(f"Email Address: {emp_2.email}")
# Display employee 2's salary
print(f"Salary: ${emp_2.pay:,.2f}")
# Display employee 2's bonus
print(f"Bonus: ${emp_2.calculate_bonus(0.10):,.2f}")

# Display manager 1's full name 
print(f"\nManager Name: {manager_1.full_name()}")
# Display manager 1's email address 
print(f"Email Address: {manager_1.email}")
# Display manager 1's salary
print(f"Salary: ${manager_1.pay:,.2f}")
# Display manager 1's bonus
print(f"Bonus: ${manager_1.calculate_bonus(0.10):,.2f}")
# Display manager 1's long term bonus 
print(f"Long Term Bonus: ${manager_1.long_term_bonus():,.2f}")

# Display manager 2's full name 
print(f"\nManager Name: {manager_2.full_name()}")
# Display manager 2's email address 
print(f"Email Address: {manager_2.email}")
# Display manager 2's salary
print(f"Salary: ${manager_2.pay:,.2f}")
# Display manager 2's bonus
print(f"Bonus: ${manager_2.calculate_bonus(0.10):,.2f}")
# Display manager 2's long term bonus 
print(f"Long Term Bonus: ${manager_2.long_term_bonus():,.2f}")