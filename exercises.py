# Exercise 1: Calculate Area of a Triangle
def calculate_area_triangle():
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = (base * height) / 2
    print("Exercise 1:", area)

calculate_area_triangle()

# Exercise 2: Calculate Simple Interest
def simple_interest():
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter rate of interest (%): "))
    time = float(input("Enter time (years): "))
    si = (principal * rate * time) / 100
    print("Exercise 2:", si)

simple_interest()

# Exercise 3: Apply a Discount
def apply_discount():
    price = float(input("Enter product price: "))
    discount_percent = float(input("Enter discount percentage: "))
    new_price = price - (price * discount_percent / 100)
    print("Exercise 3:", new_price)

apply_discount()

# Exercise 4: Convert Temperature
def convert_temperature():
    temp = float(input("Enter the temperature: "))
    unit = input("Enter the unit ('C' for Celsius, 'F' for Fahrenheit): ").upper()
    if unit == 'C':
        converted = (temp * 9/5) + 32
        print(f"Exercise 4: {temp}°C is {converted}°F")
    elif unit == 'F':
        converted = (temp - 32) * 5/9
        print(f"Exercise 4: {temp}°F is {converted}°C")
    else:
        print("Invalid unit entered.")

convert_temperature()

# Exercise 5: Sum to N
def sum_to():
    n = int(input("Enter a number: "))
    total = sum(range(1, n+1))
    print("Exercise 5:", total)

sum_to()

# Exercise 6: Find the Largest Number
def largest():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))
    print("Exercise 6:", max(a, b, c))

largest()

# Exercise 7: Calculate a Tip
def calculate_tip():
    bill_amount = float(input("Enter bill amount: "))
    tip_percent = float(input("Enter tip percentage: "))
    tip = bill_amount * tip_percent / 100
    print("Exercise 7:", tip)

calculate_tip()

# Exercise 8: Calculate Product of Numbers
def product():
    nums = input("Enter numbers separated by spaces: ").split()
    result = 1
    for num in nums:
        result *= float(num)
    print("Exercise 8:", result)

product()

# Exercise 9: Basic Calculator
def basic_calculator():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Enter operation (add, subtract, multiply, divide): ").lower()
    if operation == 'add':
        print("Exercise 9:", num1 + num2)
    elif operation == 'subtract':
        print("Exercise 9:", num1 - num2)
    elif operation == 'multiply':
        print("Exercise 9:", num1 * num2)
    elif operation == 'divide':
        if num2 != 0:
            print("Exercise 9:", num1 / num2)
        else:
            print("Cannot divide by zero.")
    else:
        print("Invalid operation.")

basic_calculator()
