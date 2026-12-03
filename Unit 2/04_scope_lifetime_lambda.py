# Global, local variables and lambda functions

value = 10  # Global variable

def show_value():
    global value
    local_value = 5
    print("Global value inside function:", value)
    print("Local value inside function:", local_value)
    value = 20

show_value()
print("Global value after function:", value)

square = lambda x: x * x
cube = lambda x: x * x * x
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

print("Square of 4:", square(4))
print("Cube of 3:", cube(3))
print("Maximum of 8 and 5:", maximum(8, 5))
print("Addition of 4 and 6:", addition(4, 6))
