def main():
    print("This is a function that checks the strength of a password.")
    password = input("Enter the password you want to check: ")
    result = check_password_strength(password)
    print(result)



def check_password_strength(password):

    # Check if the password is less than 8 characters
    if len(password) < 8:
        return " Password is too short. It must be at least 8 characters long."

    # Check if the password contains at least one uppercase letter
    if password.isupper() == False:
        return " Password must contain at least one uppercase letter."

    # Check if the password contains at least one lowercase letter
    if password.islower() == False:
        return " Password must contain at least one lowercase letter."

    # Check if the password contains at least one digit
    for char in password:
        if char.isdigit():
            break
    else:
        return " Password must contain at least one digit."

    # Check if the password contains at least one special character
    special_characters = "!@#$%^&*()-_=+[]{}|;:'\"<>,.?/"
    for char in password:
        if chr in special_characters:
            break
    else:
        return " Password must contain at least one special character."

    return " Password is strong." 


main()