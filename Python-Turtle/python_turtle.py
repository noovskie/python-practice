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
franklin = turtle.Turtle()
franklin.shape("turtle")
print(franklin.shape())
franklin.speed(1)

for i in range(2):
    franklin.forward(200)
    franklin.left(90)

franklin.penup
franklin.goto(0, 0)

franklin.pendown()


franklin.pencolor()
franklin.forward(200)
franklin.right(90)
franklin.forward(200)


