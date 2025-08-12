# Password strength checker 
# Conditions :  minimum 8 char, digit, uppercase, lowercase, special char

import re

def chech_password_strenght(password):

    if len(password) < 8:
        return "Weak: password must be at least 8 char."
    
    if not any (char.isdigit() for char in password):
        return "Weak: password must contain a digit."
    
    if not any (char.isupper() for char in password):
        return "Weak: password must contain a uppercase."
    
    if not any (char.islower() for char in password):
        return "Weak: password must contain a lowercase."
    
    if not re.search(r'[!@#$%^&*(){}<>,|\/~:;]', password):
        return "Medium: password must contain a special char."
    
    return "Strong: Your password is strong."


def password_checker():
    print("Welcome to the password strength checker.")

    while True:
        password = input("Enter your password (or type 'exit' to quit.) : ")

        if password.lower() == 'exit':
            print("Thank you for using this tool. See you later.")
            break

        result = chech_password_strenght(password)
        print(result)

# Run the password checker tool:
if __name__ == "__main__":
    password_checker()
    


