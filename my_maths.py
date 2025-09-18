def calculate (operation, a, b):
	if operation.lower() == 'add':
		return a + b
	elif operation.lower() == 'subtract':
		return a - b
	elif operation.lower() == 'multiply':
		return a * b
	elif operation.lower() == 'divide':
		return a / b
	else:
		return "operation doesnt exist"
print(calculate('multisply',9,6))
