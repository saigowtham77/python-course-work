'''
import re

pattern = r'^[A-za-z]{2,15}( [A-za-z]{2,15})+$'
name = input("Enter the name: ")
res = re.fullmatch(pattern,name)
print("Valid name" if res else "Invalid name")


import re

pattern = r'^[a-zA-Z0-9.-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
email = input("Enter the email: ")
res = re.fullmatch(pattern,email)
print("Valid email" if res else "Invalid email")


import re

pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z][\d@$!%*?&][8,}$'
password = input("Enter the password: ")
res = re.fullmatch(pattern,password)
print("Valid password" if res else "Invalid password")


import re

pattern = r'^(?:\+91|0)?[6-9]\d{9}$'
phone_number = input("Enter the phone_number: ")
res = re.fullmatch(pattern,phone_number)
print("Valid phone_number" if res else "Invalid phone_number")


'''
import re

pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z][\d@$!%*?&]{8,}$'
password = input("Enter the password: ")
res = re.fullmatch(pattern,password)
print("Valid password" if res else "Invalid password")
