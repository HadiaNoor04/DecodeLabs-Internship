import random
import string
length = int(input("Enter password length: "))
ch = string.ascii_letters + string.digits
password = ""
for i in range (length):
  password += random.choice(ch)
print("Generated Password: ",password) 