from abc import ABC, abstractmethod


class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass


class SBI(ATM):

    def withdraw(self, amount):
        print("Withdrawn amount:", amount)
        print("SBI transaction completed")


class HDFC(ATM):

    def withdraw(self, amount):
        print("Withdrawn amount:", amount)
        print("HDFC transaction completed")


s = SBI()
h = HDFC()

s.withdraw(5000)
h.withdraw(3000)