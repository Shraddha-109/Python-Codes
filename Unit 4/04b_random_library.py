# Random library

import random

print("Random number:", random.randint(1, 100))

fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Random fruit:", random.choice(fruits))

random.shuffle(fruits)
print("Shuffled list:", fruits)
