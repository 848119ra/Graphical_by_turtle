# The aim of this program is to create spot paiting. Create colored dots with 
# ten dots in each row. 

import turtle as t
import random

# Colorgram package has been used to get hold of the color palette,
# and use those colors to create spot painting. Colorgram is a library of code
# that we can extract colors from images with it. We have an image
# file and a list of all the colors extracted from the image can be obtained.
# Each item of the list is a tuple.

import colorgram

# # Extract 6 colors from an image.
colors = colorgram.extract('image.jpg', 30)
colors_list = []
for color in colors:
    red = color.rgb.r
    green = color.rgb.g
    blue = color.rgb.b
    new_color = (red, green, blue)
    colors_list.append(new_color)
print(colors_list)

# After we got the list of rgb colors, the near white colors are omitted
# from the list (those that are near 255)
color_list = [ (240, 230, 60), (219, 152, 86), (201, 8, 34), (185, 67, 29), (236, 49, 128), (42, 212, 72), (41, 86, 176), (237, 231, 3), (33, 32, 161), (201, 12, 6), (101, 180, 213), (61, 10, 41), (219, 131, 173), (228, 154, 10), (20, 147, 25), (105, 235, 163), (235, 62, 39), (198, 38, 101), (91, 209, 125), (14, 23, 65), (59, 25, 10), (15, 202, 218), (238, 161, 203), (93, 76, 10), (88, 88, 206), (238, 169, 159)]

# Then we want to use this color list to create our Hist spot painting
tim = t.Turtle()
t.colormode(255)
tim.hideturtle()
tim.penup()
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
tim.speed(0)

number_of_dots = 100


for dots in range(1, number_of_dots +1):
        tim.dot(20, random.choice(color_list))
        tim.forward(50)
    
        if dots % 10 == 0:
            tim.setheading(90)
            tim.forward(50)
            tim.setheading(180)
            tim.forward(500)
            tim.setheading(0)




# Keep window open
screen = t.Screen()
screen.exitonclick()