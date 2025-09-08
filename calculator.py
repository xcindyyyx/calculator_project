# Create a add function
def add(a, b):
    return a + b

# Create a subtract function
def subtract(a, b):
    return a - b

# Create a multiplication function
def multiply(a, b):
    return a * b

# Create a dividing function
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b