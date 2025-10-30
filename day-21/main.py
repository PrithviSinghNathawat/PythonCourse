from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
r_paddle=Paddle(350,0)
l_paddle=Paddle(-350,0)
ball = Ball()
scoreboard = Scoreboard()

screen.setup(width=800,height=600)
screen.bgcolor("black")
screen.title("Pong Game!")
screen.tracer(0)


game_is_on = True
while game_is_on:
    time.sleep(ball.pace)
    ball.move()
    screen.update()
    screen.listen()
    screen.onkey(r_paddle.move_up,"Up")
    screen.onkey(r_paddle.move_down,"Down")
    screen.onkey(l_paddle.move_up,"w")
    screen.onkey(l_paddle.move_down,"s")
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()
    
    if ball.distance(r_paddle) < 60 and ball.xcor() >330 or ball.distance(l_paddle) < 60 and ball.xcor() <-330:
        ball.bounce_p()
    
    if ball.xcor() > 370: 
        x=ball.xcor()
        ball.reset(x)
        l = scoreboard.l_score + 1
        r = scoreboard.r_score 
        scoreboard.update_score(l,r)
        
    if ball.xcor() < -370: 
        x=ball.xcor()
        ball.reset(x)
        l = scoreboard.l_score 
        r = scoreboard.r_score + 1
        scoreboard.update_score(l,r)
screen.exitonclick()