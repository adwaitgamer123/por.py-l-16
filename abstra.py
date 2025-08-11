from abc import ABC,abstractmethod

class animal(ABC):
    @abstractmethod
    def move(self):
        pass
class human(animal):
    def move(self):
        print("I can walk and run") 
class snake(animal):
    def move(self):
        print("I can glide")
class rabbit(animal):
    def move(self):
        print("I can hop")

obj1 = human()
obj1.move()
obj2 = snake()
obj2.move()
obj3 = rabbit() 
obj3.move()                           
    
