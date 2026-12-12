class UpiPayment:
    def pay(self,amount):
        print(f"paid {amount} using UPI")

class CreditCardPayment:
    def pay(self, amount):
        print(f"paid {amount} using Credit Card")

class DebitCardPayment:
    def pay(self, amount):
        print(f"paid {amount} using Debit Card")


def make_payment(payment_type, amount):
    payment_type.pay(amount)

make_payment(CreditCardPayment(), 100)
make_payment(DebitCardPayment(), 200)
make_payment(UpiPayment(), 300)
