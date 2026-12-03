# File methods and file-related exceptions

try:
    file = open("student.txt", "r")
    print("File name:", file.name)
    print("File mode:", file.mode)

    print("Read:", file.read(10))
    print("Current position:", file.tell())

    file.seek(0)
    print("First line:", file.readline())

    file.seek(0)
    print("All lines:", file.readlines())

except FileNotFoundError:
    print("File not found. Create student.txt first.")
except PermissionError:
    print("You do not have permission to open this file.")
else:
    print("File operations completed successfully.")
finally:
    try:
        file.close()
        print("File closed.")
    except NameError:
        pass
