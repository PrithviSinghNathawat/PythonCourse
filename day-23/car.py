from turtle import Turtle
import random
import time

COLOR=["red","black","blue","green","brown","yellow"]

class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.all_cars=[]
        self.spd=5
        
    
    def spawn(self):
        x = random.randint(0,4)
        if x == 3:
            car=Turtle("square")
            car.shapesize(stretch_len=1,stretch_wid=0.5)
            car.penup()
            car.y= random.randint(-220, 220)
            car.goto(270,car.y)
            car.col=random.randint(0,5)
            car.color(COLOR[car.col])
            self.all_cars.append(car)
        
    
    def move(self):
        for cr in self.all_cars:
            cr.backward(self.spd)
    
    def reset(self):
        self.spd += 5
        