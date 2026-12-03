# Tuples and sets

roll_numbers = (1, 2, 3, 4, 5)
print("Tuple:", roll_numbers)
print("Tuple element:", roll_numbers[0])
print("Tuple slice:", roll_numbers[1:4])
print("Tuple concatenation:", roll_numbers + (6, 7))

course_a = {1, 2, 3, 4}
course_b = {3, 4, 5, 6}

print("Union:", course_a | course_b)
print("Intersection:", course_a & course_b)
print("Difference A-B:", course_a - course_b)
print("Symmetric difference:", course_a ^ course_b)
print("Is A subset of B?", course_a.issubset(course_b))
print("Is A superset of B?", course_a.issuperset(course_b))

course_a.add(7)
course_a.discard(1)
print("Updated set:", course_a)

squares = {x * x for x in range(1, 11) if x % 2 == 0}
print("Squares of even numbers:", squares)
