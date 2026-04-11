# Create a Product class with name and price. Create an Electronics child that adds warranty_years using super().
# Create a Bird class with a describe() method. Create a Parrot child that uses super().describe() and adds "and I can talk!".
# Create a Account class with a display() method. Create a SavingsAccount that extends display() using super() to also show the interest rate.

class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
class Electronic(Product):
    def __init__(self,name,price,warranty_years):
        super().__init__(name,price)
        self.warranty_years=warranty_years


product1=Electronic("razor",1200,1)
print(product1.name)




class Bird():
    def describe(self):
        return "I am a bird"
class Parrot(Bird):
    def describe(self):
        parent_met=super().describe()
        return f"{parent_met} and I can talk"
bird1=Parrot()
print(bird1.describe())





class Account:
    _interest_rate=5
    def __init__(self,Name,age,sex):
        self.__balance=0
        self.name=Name
        self.age=age
        self.sex=sex
    def add_balance(self,amount):
        self.__balance+=amount
        return "success"
    @property
    def show_balance(self):
        return self.__balance
    def withdraw(self,withdraw_amount):
        if withdraw_amount>self.__balance:
            return "Insufficeint amount"
        self.__balance-=withdraw_amount
        return f"{withdraw_amount} is withdrawn"
        
    def display(self):
        return f"Details={self.__balance,self.name,self.age,self.sex}"

class SavingAccount(Account):
    def display(self):
        parent_met=super().display()
        return f"{parent_met,"Interest=",self._interest_rate}"

Account1=Account("Pragyan",18,"male")
print(Account1.display())

Account2=SavingAccount("Nirajan",18,"Female")
print(Account2.display())