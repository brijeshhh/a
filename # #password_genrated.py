# #password creation
# user take input int 1-9
# user take string A -Z ,
# user take string a - z,
# user take specail charecters @
# #,$,&..


import random
import string

def generate_password(length):
    # Mandatory characters
    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice(string.punctuation)

    # Remaining characters
    remaining_length = length - 4
    all_chars = string.ascii_letters + string.digits + string.punctuation
    remaining_chars = random.choices(all_chars, k=remaining_length)

    # Combine and shuffle
    password_list = [uppercase, lowercase, digit, special] + remaining_chars
    random.shuffle(password_list)

    return ''.join(password_list)
print(generate_password(15))

# ---- Main Program ----
# length = int(input("Enter password length (minimum 15): "))

# if length < 15:
#     print("❌ Password length must be at least 15 characters.")
# else:
#     print("✅ Generated Secure Password:")
#     print(generate_password(length))
