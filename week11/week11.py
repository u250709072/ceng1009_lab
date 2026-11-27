# n = int(input('Enter a number: '))
# def fizz_buzz(n):
#     if n % 3 == 0:
#         return 'Fizz'
#     elif n % 5 == 0:
#         return 'Buzz'
#     elif n % 3 == 0 and n % 5 == 0:
#         return 'FizzBuzz'
#     else:
#         return n
#
# for num in range(1, n+1):
#     print(fizz_buzz(num))


# num = int(input("Enter a number: "))
# def sum_digits(num):
#     num = str(num)
#     sum = 0
#     for digit in num:
#         sum += int(digit)
#     return sum
# print(sum_digits(num))


# def digit_sum(n):
#     sum = 0
#     while n > 0:
#         sum += n % 10
#         n //= 10
#     return sum
# print(digit_sum(1234))


# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result += s[i].upper()
#         else:
#             result += s[i].lower()
#     return result
# print(alternate_case("Hello World"))

# import turtle
# def draw_polygon(t,sides,length):
#    for i in range(sides):
#        t.fd(length)
#        t.lt(360/sides)
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t=turtle.Turtle()
# t.pensize(3)
# colors = ["red","yellow","blue"]
# for i in range(3):
#     t.penup()
#     t.goto(-150+i*120,-30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t,i+3,60)
# wn.exitonclick()

# import turtle
# def filled_square(t,size,color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range (4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
# t=turtle.Turtle()
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# for i in range(5):
#     t.penup()
#     t.goto(-165+i*70,-25)
#     t.pendown()
#     if i % 2 == 0:
#         filled_square(t,50,"red")
#     else:
#         filled_square(t,50,"blue")
# wn.exitonclick()

# import turtle
# def draw_square(t,size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# tess = turtle.Turtle()
# tess.pensize(3)
# tess.speed(0)
# for i in range(12):
#     draw_square(tess,80)
#     tess.left(30)
#
# wn.exitonclick()

# import turtle
# def draw_square(t,size,is_filled):
#     if is_filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if is_filled:
#         t.end_fill()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# size = 40
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120+col*size,120+row*size)
#         t.pendown()
#         draw_square(t,size,(row+col)%2==0)
#
# wn.exitonclick()

