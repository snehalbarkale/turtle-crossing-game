from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
MOVE_BACKWARDS = -10
FINISH_LINE_Y = 280


class Myturtle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.left(90)
        self.penup()
        self.start()

    def go_up(self):
        self.forward(MOVE_DISTANCE)

    def go_down(self):
        self.forward(MOVE_BACKWARDS)

    def start(self):
        self.goto(STARTING_POSITION)

    def finish(self):
        if self.ycor() > FINISH_LINE_Y:
            return True
        else:
            return False