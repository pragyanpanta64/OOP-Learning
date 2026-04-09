class BankAccount:
    __total_account=0
    def __init__(self,name,account_num,age,sex):
        self.__name=name
        self.__account_num=account_num
        self.__age=age
        self.__sex=sex
        self.__balance=0
        self.__transaction=[]
        BankAccount.__total_account+=1
    @property
    def name(self):
        return self.__name
    @property
    def account_num(self):
        return self.account_num
    @property
    def age(self):
        return self.__age
    @property
    def sex(self):
        return self.__sex
    @property
    def balance(self):
        return self.__balance
    @property
    def transaction(self):
        return self.__transaction.copy()
    
    def deposit(self,deposit_amount):
        if deposit_amount<=499:
            raise ValueError("deposit amount must be >=500")
        self.__balance+=deposit_amount
        self.__transaction.append(f"+${+deposit_amount}")
        return "success"
    def withdraw(self,withdrawn_amount):
        if withdrawn_amount>self.__balance or withdrawn_amount<0:
            raise ValueError("The amount must be greater than 0 and within the balance")
        self.__balance-=withdrawn_amount
        self.__transaction.append(f"-${withdrawn_amount}")
        return "success"
    def transfer(self,account,transfer_amount):
        account.__balance+=transfer_amount
        self.__balance-=transfer_amount
        self.__transaction.append(f"-${transfer_amount}")
        account.__transaction.append(f"+${transfer_amount}")

account1=BankAccount("Pragyan","97623456",18,"male")
account2=BankAccount("Nirajan","97698532",17,"male")
print(account1.deposit(500))
print(account1.balance)
account1.transfer(account2,500)
print(account1.balance)
print(account1.transaction)
print(account2.balance)
print(account2.transaction)
    
    

    