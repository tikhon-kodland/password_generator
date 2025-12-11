import random

s = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
n = int(input("Введите длину пароля: "))
password = ""

for i in range(n):
    password += random.choice(s)

print(password)
