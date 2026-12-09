# Module 15, Problem 1 

# Define the M15P1employee class and its methods 
class M15P1employee:

    # Initialize each employee with a first name, last name, and salary 
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    # Return the employee's full name 
    def full_name(self):
        return '{} {}'.format(self.first, self.last)

    # Calculate and return the employee's bonus based on bonus rate 
    def calculate_bonus(self, bonus_rate):
        return self.pay * bonus_rate



