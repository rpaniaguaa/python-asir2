class Robot:
    def __init__(self,x=0.0,y=0.0,speed=0.0):
        self.x = float(x)
        self.y = float(y)
        self.speed = float(speed)
        if  0 < self.speed <= 10:
            self.speed = float(speed)

        elif self.speed < 0:
            self.speed=0.0

        elif self.speed > 10:
            self.speed = 10.0
            
    
    def accelerate(self):
        self.speed+=0.5

        if self.speed > 10.0:
            self.speed=10.0
            

    def decelerate(self):
        self.speed-=0.5

        if self.speed < 0.0:
            self.speed=0.0
    
    def up(self):
        self.y+=self.speed

    def down(self):
        self.y-=self.speed
            
    def left(self):
        self.x-=self.speed

    def rigth(self):
        self.x+=self.speed

    def __str__(self):
        return f"Robot(x={self.x}, y={self.y}, speed={self.speed})"

rob1 = Robot(1,1,3)

rob1.accelerate()
rob1.decelerate()
rob1.rigth()
rob1.left()
rob1.left()
rob1.left()

rob1.up()
rob1.up()

rob1.down()


print(rob1)