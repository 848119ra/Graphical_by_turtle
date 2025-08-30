# We are going to draw shapes of 3 to 10 sides and each shape is drawn
# with a random color and each of the sides have length of 100

# From the turtle module import Turtle class
from turtle import Turtle
import random

# Create a Turtle object
tim = Turtle()

colors = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]

# importing Turtle
# tim = turtle.Turtle()

for side_number in range(3, 11):
    tim.color(random.choice(colors))
    for _ in range(side_number):
       
        angle = 360 / side_number
        tim.forward(100)
        tim.right(angle)

    




