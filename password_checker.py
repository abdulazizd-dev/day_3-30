password = input("Create a password: ")

if len(password) < 8:
    print("Password is too short!")
elif password.isdigit():
    print("Password must contain letters!")
elif password.isalpha():
    print("Password must contain numbers!")
else:
    print("Password accepted!")
