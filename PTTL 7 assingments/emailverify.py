import re

def is_valid_email(email):

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    
    
    if re.fullmatch(pattern, email):
        return True
    else:
        return False

email = input("Enter email to validate: ")
if is_valid_email(email):
    print(f"'{email}':  Valid")
else:
    print(f"'{email}': Invalid")