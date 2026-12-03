# String slicing and formatting

name = input("Enter full name: ")
email = input("Enter email address: ")
mobile = input("Enter mobile number: ")

parts = name.split()
first_name = parts[0] if parts else ""
last_name = parts[-1] if len(parts) > 1 else ""

email_parts = email.split("@")
username = email_parts[0]
domain = email_parts[1] if len(email_parts) > 1 else ""

print("\nFirst name:", first_name)
print("Last name:", last_name)
print("Name reversed:", name[::-1])
print("Email username:", username)
print("Email domain:", domain)
print("Last four mobile digits:", mobile[-4:])
print("First character (positive index):", name[0] if name else "")
print("Last character (negative index):", name[-1] if name else "")

print(f"\nStudent: {name}, Email: {email}, Mobile: {mobile}")
print("Student: {}, Email: {}".format(name, email))
