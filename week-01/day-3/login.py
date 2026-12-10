# Day 3, exercise 3
# Correct username: admin      Correct password: python123
# Ask:   Username:
# Ask:   Password:
# Print: Access granted.   or   Access denied.


correct_username = "admin"
correct_password = "python123"

username = input("Username: ")
password = input("Password: ")

if username == correct_username and password == correct_password:
    print("Access granted.")
else:
    print("Access denied.")
  
