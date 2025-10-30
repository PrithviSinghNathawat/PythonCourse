from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.score = 0
        with open("snake_game\data.txt") as data:
            self.high_score = int(data.read())
        self.hideturtle()
        self.score=0
        self.clear()
        self.color("white")
        self.goto(x=0,y=265 )
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score:{self.score} High Score: {self.high_score}",align="center",font=("Arial",20,"normal"))

    
    def reset(self):
        if self.score > self.high_score:
            with open("snake_game\data.txt","w") as file:                
                file.write(str(self.score))            
                self.high_score = self.score
        self.score = 0
        self.update_scoreboard()
        
    def increase_score(self):
        self.clear()
        self.score+=1
        self.update_scoreboard()
