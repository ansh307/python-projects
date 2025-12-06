# ANSH SONI 0103CS221072

# a user exist
registered_username = "user1"
registered_password = "pass123"

# Ask for options
print("Choose an option:")
print("1. Register")
print("2. Login")
print("3. Change password")
print("4. Exit")

option = input("Enter option number: ")

if option == '1':  # Register
    new_username = input("Enter new username: ")
    new_password = input("Enter new password: ")
    registered_username = new_username
    registered_password = new_password
    print("Registration successful!")
    
    # login after registering
    print("Do you want to loginn (y/n)")
    login_after_register = input().lower()
    if login_after_register == 'y' or login_after_register == 'yes':
        username = input("Enter username: ")
        password = input("Enter password: ")
        if username == registered_username and password == registered_password:
            print("Login successful!!!!")
        else:
            print("Invalid credentialls1!!")
    else:
        print("You have chosennot to log in.")

elif option == '2':  # Login
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == registered_username and password == registered_password:
        print("Login successful!!!")
    else:
        print("Invalid credentials!.")

elif option == '3':  # Change password
    print("Change password:")
    username = input("Enter username: ")
    old_password = input("Enter current password: ")
    if username == registered_username and old_password == registered_password:
        new_password = input("Enter new password: ")
        registered_password = new_password
        print("Password changed successfully!")
    else:
        print("Invalid username or password.")

elif option == '4':  # Exit
    print("Exiting thanks for visiting.")
else:
    print("CHose a walid option.")
