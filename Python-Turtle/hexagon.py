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
screen.title("Hexagon")
screen.setup(800, 600)

# Create the turtle
t = turtle.Turtle()
t.speed(5)
t.pensize(3)
t.color("black")

# Draw a hexagon
for i in range(6):
    t.forward(100)
    t.left(60)

# Keep the window open
turtle.done()
