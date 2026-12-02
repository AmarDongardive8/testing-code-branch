
from abc import ABC , abstractmethod
#  high level module (business logic)
class NotificationService:

    def __init__(self,channel:"ServiceChannel"):
        self.channel = channel


    def notify(self):
        self.channel.send("Hi am AMAR")
        

#  abstraction (used like channel for comunication between hight level to low level module)
class ServiceChannel(ABC):

    @abstractmethod

    def send(self,message):
        pass


#  low level module 

class EmailService(ServiceChannel):

    def send(self, message):
        print(f"Sending a Mail {message} !!!")

class SMSService(ServiceChannel):

    def send(self, message):
        print(f"Sending a SMS {message} !!!")



email = EmailService()
no = NotificationService(email)

no.notify()

