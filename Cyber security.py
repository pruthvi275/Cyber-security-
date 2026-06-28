password = input("Enter your password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

special = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"

for ch in password:
    if 'A' <= ch <= 'Z':
        has_upper = True
    elif 'a' <= ch <= 'z':
        has_lower = True
    elif '0' <= ch <= '9':
        has_digit = True
    elif ch in special:
        has_special = True

if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
    print("Password is Strong")
else:
    print("Password is Weak")
    print("Password should have:")
    if len(password) < 8:
        print("- At least 8 characters")
    if not has_upper:
        print("- At least one uppercase letter")
    if not has_lower:
        print("- At least one lowercase letter")
    if not has_digit:
        print("- At least one number")
    if not has_special:
        print("- At least one special character")