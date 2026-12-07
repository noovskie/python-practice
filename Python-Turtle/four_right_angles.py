import turtle

# Create the screen (the window the turtle draws in). Do not modify.
screen = turtle.Screen() 


# --- Setup code. Do not modify. ---
# Turtle draws inside a regular window. The two following lines
# find that window and make it stay on top of Thonny, so you can
# watch your drawing without it hiding behind other windows.
root = screen.getcanvas().winfo_toplevel()   # get the turtle window
root.attributes("-topmost", True)            # keep it in front
# --- End of setup code ---
# --- Enter your code here ---
import math
screen = turtle.Screen()
screen.title("Four Right Angle Triangles")
screen.setup(width=800, height=600)

# Create the turtle
t = turtle.Turtle()
t.speed(5)
t.pensize(3)

# Triangle dimensions
base = 120
height = 90

# Calculate the hypotenuse using Pythagorean Theorem
hypotenuse = math.sqrt(base ** 2 + height ** 2)

# Starting position (bottom-right)
x = 120
y = -180

# Triangle colours in drawing order
colours = ["green", "red", "yellow", "purple"]

# Draw four triangles
for colour in colours:

    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()

    t.color(colour)

    # Draw the base
    t.forward(base)

    # Draw the height
    t.left(90)
    t.forward(height)

    # Draw the hypotenuse
    angle = math.degrees(math.atan2(-height, -base))
    t.setheading(angle)
    t.forward(hypotenuse)

    # Move toward the top-left
    # Pen stays up to avoid connecting lines
    x -= 60
    y += 60

turtle.done()

