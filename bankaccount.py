class BankAccount:
    def __init__ (self, name, balance = 0):
        self.owner = name
        self.balance = balance
        
    def __str__ (self):
        return f"{self.owner}: ${self.balance}"
    def deposit(self, n):
        if n <= 0:
            raise ValueError ("Deposite need to greater than 0")
        self.balance += n
    def withdraw(self, n):
        if n <= 0:
            raise ValueError ("Withdraw is greater 0")
        if n > self.balance:
            raise ValueError ("Not enough balance")
        self.balance -= n
    @classmethod
    def from_owner(cls, name):
        return cls(name)
    
    @property
    def balance(self):
        return self._balance 
    @balance.setter
    def balance(self, balance):
        if balance < 0:
            raise ValueError ("Balance cannot be negative")
        self._balance = balance
   

def main():
    ## Cách 1
    '''money = BankAccount("CHieu")
    print(money)
    money.deposit(50)
    print(money)
    money.withdraw(20)
    print(money)
    '''
    ## Cách 2
    money = BankAccount.from_owner("TTT")
    money.deposit(100)
    print(money)

if __name__ == "__main__":
    main()
    
        