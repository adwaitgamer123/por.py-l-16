from abc import ABC,abstractmethod

class demo(ABC):
    def display(self,x):
        print("The pass value is",x)
    @abstractmethod
    def task(self):
        print("I am Untouchable")
class child(demo):
    def task(self):
        print("I am Reachable")

d = child()
d.display("adwait") 
d.task()               

  
