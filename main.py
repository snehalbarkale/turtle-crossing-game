from turtle import Screen
from cars import Cars
from myturtle import Myturtle
import time
from scoreboard import Scoreboard

screen = Screen()
screen.title("Turtle Crossing Game")
screen.tracer(0)
screen.setup(width=600, height=600)

cars = Cars()
myturtle = Myturtle()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(myturtle.go_up, "Up")
screen.onkey(myturtle.go_down, "Down")

is_game_on = True
while is_game_on:
    time.sleep(0.1)
    screen.update()
    cars.create_cars()
    cars.move_cars()
    for car in cars.all_cars:
        if car.distance(myturtle) < 20:
            is_game_on = False
            scoreboard.game_over()
    if myturtle.finish():
        myturtle.start()
        cars.level_up()
        scoreboard.increase_level()

screen.exitonclick()