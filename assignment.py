#step 1: Ask user for first input number

num1 = float(input("Enter the first number: "))

#step 2: Ask user for second input number

num2 = float(input("Enter the second number: "))

#step 3: Ask user to input operation symbol

operation = (input("Enter operator(+, -, *, /, %): "))

#step 4: Use if-elif-else to perform the operation

if operation == "+":
	result = num1 + num2
	print(f"{num1} + {num2} = {result}")

elif operation == "*":
	result = num1 * num2
	print(f"{num1} * {num2} = {result}")

elif operation == "-":
	result = num1 - num2
	print(f"{num1} - {num2} = {result}")

elif operation == "%":
	result = num1 % num2
	print(f"{num1} % {num2} = {result}")

elif operation == "/":
	if num2 != 0:
		result = num1 / num2
		print(f"{num1} / {num2} = {result}")
	else:
		print("Error: cannot divide by zero")
else:
	print("invalid operator. Please use +, -, *, /, or %")