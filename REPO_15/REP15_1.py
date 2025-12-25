import turtle

# # 1
# for i in range(4):
#     forward(150)
#     left(90)

# # 2
# forward(100)
# left(90)
# forward(200)
# goto(0, 0)

# bgcolor("pink")
# circle(80)

# # 4
# circle(100, 90)
# circle(50, 90)
# circle(100, 90)
# circle(50, 90)

t = turtle.Turtle()
t.color("black")
t.begin_fill()
for i in range(5):
    t.forward(100)
    t.left(180 - 36)
t.end_fill()
while True:
    ...
