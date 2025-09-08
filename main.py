from calculator import add, subtract, multiply, divide
import pyfiglet

result = pyfiglet.figlet_format("Calculator", font = "bulbhead" )
print(result)

print("2 + 3 =", add(2,3))          # Output: 5
print("0 - (-5) =", subtract(0,-5)) # Output: 5
print("-1 * -2 =", multiply(-1,-2)) # Output: 2
print("10 / 2 =", divide(10,2))     # Output: 5.0