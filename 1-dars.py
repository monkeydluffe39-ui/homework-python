# print("Hello world", end=" ")
# print('Wassup') 
# son = 12
# kasr = 3.5
# matn = "Bugun ob-havo yaxshi"
# print(matn, son, sep=" | ")
# print(kasr + son)

# a = input("Ism kiriting:")
# print("salom", a)

# a = input("son kiriting:")
# b = input("son kiriting:")
# c = int(a) + int(b)
# print(c)

# a = int(input("son kiriting:"))
# b = int(input("son kiriting:"))
# print(a+b)

# a = 20
# b = 4
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a**b)
# print(a%b)

# a = "Madina"
# b = 17
# print(a, "ertaga", b, "ga to'ladi")
# print("{} ertaga {} ga to'ladi".format(a, b))
# print(f"{a} ertaga {b} ga to'ladi")

# ism = input("Ismingiz:")
# print(ism)
# print(ism.upper())
# print(ism.lower())
# print(ism.title())
# print(ism * 3)
# print(ism == "Bobur")

# a = int(input("Son kiriting:"))
# print(a//100+a%10+(a//10)%10)

# a = float(input("Son kiriting:"))
# print(a*3.14*2)

# a = int(input("Son kiriting:"))
# b = 2026 - a
# print(f"Siz {b}-yilda tug'ulgansiz")

# a = int(input("Son kiriting:"))
# print((a-32)*5/9)

# a = int(input("Son a kiriting:"))
# b = int(input("Son b kiriting:"))
# print(f"a = {b}")
# print(f"b = {a}")

# a = int(input("kengligini kiriting:"))
# b = int(input("buyini kiriting:"))
# print((a**2+b**2)**0.5)

# non = 8000
# sut = 12000
# tuxum = 15000
# a = int(input("Nechta non oldingiz:"))
# b = int(input("Nechta sut oldingiz:"))
# c = int(input("Nechta tuxum oldingiz:"))
# d = non*a+sut*b+tuxum*c
# print(d-d*10/100)

# a = int(input("Son kiriting:"))
# print(f"Siz {a}-yilda tug'ulgansiz.", end=" ")
# if a > 17:
#     print("Siz kattasiz")

# a = 320
# b = 80
# c = 60
# d = a/b*c
# e = int(input("Tezlikni kiriting:"))
# f = a/e*c
# g = d - f
# print(f"4 soat 0 minut | Tejash: {g} minut")

# from datetime import datetime
# now = datetime.now()
# formatted = now.strftime("Bugun: %A, %d-%m-%Y, soat %H:%M")
# print(formatted)

# a = 5
# b = 6
# if a > b:
#     print("Hello")
# else:
#     print("Wassup")

# a = 6
# b = 1
# if a < b or b%2==0:
#     print("Hello")
# else:
#     print("Nice")

# a = 14

# a = 100
# while a>= 1:
#     print(a, end=" ")
#     a -= 5 

# for i in range(10, 0, -2):
#     print(i, end=" ")
# print(end="\n")
# for a in range(10, 100):
#     print(a, end=" ")

# for i in range(100):
#     if i%3==0:
#         print(i, end=" ")
#     print(" . ", end="")

# a = 0
# for i in range(1, 10):
#     a = a * 10 + 1
#     print(a * i)

# a = "*"
# for i in range(10, 0, -1):
#     print(a * i)

# a = "*"
# for i in range(1, 6):
#     print(a * i)
# for j in range(4, 0, -1):
#     print(a * j)

# for i in range(1, 8):
#     if i == 1 or i == 7:
#         print("$ "*7)
#     elif i > 1 and i < 8:
#         print("$", " "*9, "$")

import turtle
turtle.pensize(4)
turtle.pencolor("red")

turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(45)
turtle.forward(100)
turtle.right(135)
turtle.forward(100)
turtle.right(45)
turtle.forward(100)
turtle.right(45)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)
turtle.forward(100)
turtle.right(90)

turtle.done()