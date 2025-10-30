import time
from turtle import Screen
from player import Player
from car import Car
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600,height=600)
screen.tracer(0)
player=Player()
screen.listen()
car=Car()
scoreboard=Scoreboard()



game_is_on=True
while game_is_on:
    car.spawn()
    car.move()
    
    time.sleep(0.1)    
    screen.update()
    screen.onkey(player.move,"space")

    for cr in car.all_cars:
        if cr.distance(player) < 15:
            game_is_on = False
            scoreboard.gameover()

    if player.ycor() > 240:
        scoreboard.update_score()
        player.reset()
        car.reset()

    
    

screen.exitonclick()
