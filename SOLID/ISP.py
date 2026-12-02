#interface segrecation Prnciple 

from abc import ABC , abstractmethod

class Eeatable(ABC):

    @abstractmethod
    def eat(self):
        pass

class Workable(ABC):

    @abstractmethod
    def work(self):
        pass

class Robot(Workable):

    def work(self):
        print("Robot is Working !!!!")

class Empployee(Eeatable,Workable):

    def eat(self):
        print("worker is Eeating !!!")

    def work(self):
        print("worker is Working !!!!")

r = Robot()
r.work()


e = Empployee()
e.eat()
e.work()