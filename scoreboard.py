from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        self.score = 1
        super().__init__()
        self.color("black")
        self.penup()
        self.goto(-220, 250)
        self.write(f"Level {self.score}", align="left", font=("Calibre", 20, "normal"))
        self.hideturtle()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Level {self.score}", align="left", font=("Calibre", 20, "normal"))

    def increase_level(self):
        self.score += 1
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Calibre", 30, "normal"))
