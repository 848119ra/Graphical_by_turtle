# the program draws a colored random walk, a stochastic process in mathematics, 
# with turtle module in Python standard library.
import turtle as t
import random

tim = t.Turtle()
t.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b) # the function returns color as a tuple
    return color

tim.speed("fastest")
tim.pensize(5)

for _ in range(200):
    tim.color(random_color())
    tim.forward(30)
    tim.setheading(random.choice([0, 90, 180, 270]))
