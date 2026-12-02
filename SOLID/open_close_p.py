from abc import ABC , abstractmethod

class Paymentmethod(ABC):
    @abstractmethod
    def pay(self,amount):
        pass



# ---------------------------------------------------------------------------
# now we can add more methods without modefing any existing code that's call OCP 

class UPIPayment(Paymentmethod):
    def pay(self,amount):
        print(f"Payment suceesfull using UPI Payment amount is {amount}")


class CreditPayment(Paymentmethod):
    def pay(self,amount):
        print(f"Payment suceesfull using CreditCard Payment amount is {amount}")


class DebitcardPayment(Paymentmethod):
    def pay(self,amount):
        print(f"Payment suceesfull using Debitcard Payment amount is {amount}")

# ----------------------------------------------------------------------------


class Paymentprocesser:
    def procees_payment(self,payment_method:Paymentmethod,amount):
        payment_method.pay(amount)

# ----------------------------------------------------------------------------

debit = DebitcardPayment()
credit = CreditPayment()
payment_process = Paymentprocesser()

# ----------------------------------------------------------------------------

payment_process.procees_payment(credit,500)
