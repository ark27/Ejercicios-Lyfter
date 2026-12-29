class BankAccount:
    def __init__(self):
        self.balance = 0

    def add_money(self, amount):
        self.balance += amount
        return self.balance

    def subtract_money(self, amount):
        self.balance -= amount
        return self.balance

    
class SavingsAccount(BankAccount):
    def __init__(self, initial_amount,min_amount=1000):

        if initial_amount < min_amount :
            raise ValueError ("minimum amount to create account is 1000")        
        self.min_amount= min_amount
        self.balance = initial_amount

    def subtract_money(self, amount):
        if (self.balance - amount) < self.min_amount: 
            raise ValueError ("The balance cannot fall below the minimum")
        else:
            self.balance -= amount

            return self.balance

def main():
    try:
        initial_amount = float(input("What is the initial amount in your account? "))
        my_savings = SavingsAccount(initial_amount)
        my_savings.add_money(500)
        my_savings.subtract_money(2000)

    except ValueError as error:
        print(f"Error: {error}")

    else:
        print(f"initial amount of: {initial_amount}, you added 500 and subtracted 2000, your balance is: {my_savings.balance}")   

if __name__ == "__main__":
    main()