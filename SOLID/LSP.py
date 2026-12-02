from abc import ABC , abstractmethod


class BankAccount(ABC):

    def __init__(self,amount):
        self.Balance = amount

    @abstractmethod
    def deposit_amount(self,amount):
        pass

    
class WidroableAccount(BankAccount):

    def __init__(self, amount):
        super().__init__(amount)

    @abstractmethod
    def widrow_amount(self,amount):
        pass


class SavingAcount(WidroableAccount):

    def __init__(self, amount):
        super().__init__(amount)

    def deposit_amount(self,amount):
        self.Balance += amount
        print(f"Amount Deposite succesfully current balance is - RS {self.Balance}")

    def widrow_amount(self,amount):
        if self.Balance >  amount:
            self.Balance -= amount
            print(f"RS. {amount} is Succesfully widrow your current balnce is {self.Balance}")
        else:
            print("Insuficiant Balance in your acount !!!")


class FixwdDeposite(BankAccount):

    def __init__(self, amount):
        super().__init__(amount)

    def deposit_amount(self,amount):
            self.Balance += amount
            print(f"Amount Deposite succesfully current balance is - RS {amount}")


sa = SavingAcount(1000)
sa.deposit_amount(1000)
sa.widrow_amount(5000)


fd = FixwdDeposite(1000)
fd.deposit_amount(200)

        