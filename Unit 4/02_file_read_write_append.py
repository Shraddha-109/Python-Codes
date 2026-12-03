# Write, read and append student records

file = open("student.txt", "w")
name = input("Enter student name: ")
roll = input("Enter roll number: ")
file.write("Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.close()

file = open("student.txt", "r")
print("\nFile contents:")
print(file.read())
file.close()

file = open("student.txt", "a")
file.write("Additional record: Student details saved\n")
file.close()

file = open("student.txt", "r")
print("Reading line by line:")
for line in file:
    print(line.strip())
print("All lines:", file.readlines())
file.close()
