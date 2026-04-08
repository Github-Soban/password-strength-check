import re

def check_password_strength(password):
    if len (passowrd) < 8:
        return "weak: Less then 8 characters"
    if not re.search(r'[a-z]', password):
        return "Weak: No lowercase letters"
    if not re.search (r'[0-9]', password):
        return "Weak: No 0-9 Numbers"
    if not re.search(r'[^a-zA-Z0-9]', password):
        return "Weak: No Symbol"
    return "strong"

password_to_ckeck = input("Write password: ")
strength = check_password_strength(password_to_check)
print(f"Password Strength: {strength}")
        
    
