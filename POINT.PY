class point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        return f"x={self.x},y={self.y}"
    def __lt__(self,other):
        if self.x<other.x and self.y<other.y:
            return("THE FIRST SET OF VALUE IS GRAETER THAN THE SECOND ONE.")
        else:
            return("THE SECOND SET OF VALUE IS GRAETER THAN THE FIRST ONE.")
        
ob=point(23,54)
ob1=point(21,22) 
print(ob)
print(ob1)
print(ob<ob1)       
         
