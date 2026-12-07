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
screen = turtle.Screen()
screen.title("Four Equilateral Triangles")

t = turtle.Turtle()
t.speed(2.5)
t.pensize(3)
t.color("blue")

t.penup()
t.goto(-50, -50)
t.setheading(0)
t.pendown()


size = 90

# Draw four progressively bigger triangles
for i in range(4):

    for j in range(3):
        t.forward(size)
        t.left(120)

    # Return to the original starting point
    # The triangle is closed, so the turtle is already there.

    # Increase the size for the next triangle
    size += 35

turtle.done()
