import turtle
turtle.bgcolor("black")
turtle.color("dark blue")
turtle.fillcolor("blue")
def sqtfun():
    size = 5
    for i in range(20):
        for j in range(4):
            turtle.forward(size)
            turtle.left(90)
        size = size + 10
sqtfun()