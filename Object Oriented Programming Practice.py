class BankAccount:
    def __init__(self,pin,account_num,balance = 0):
        self.account_num = account_num
        self.__balance = balance
        self.__pin = pin

    def __authenticate(self,input_pin):
        return input_pin == self.__pin
    def get_balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount > 0 :
            self.__balance += amount
            return f"U have deposited: {amount}"
        else:
            return f"amount must be greater than 0"

    def withdraw(self,input_pin,amount):
        if not self.__authenticate(input_pin):
            return  " Invalid pin. transaction failed"
        if amount > self.__balance:
            return "Insufficient funds"
        self.__balance -= amount
        return f"Withdraw GHS {amount}. New balance : {self.__balance}"
class BankAccount:
    def __init__(self,owner,pin,balance=0):
        self.owner = owner
        self.__pin = pin
        self.__balance = balance


    def change_pin(self,old_pin,new_pin):
        if self.__pin == old_pin:
            self.__pin = new_pin
            return "you pin is change successfully"
        else:
            print("Wrong old pin")

    def check_mee(self,name):
        return self.owner == name


    def lock_acc(self):
        self.__locked = True
        return "Account has been locked"

    def deposit(self,amount):
        if amount < 0:
            return "funds must be greater than 0"
        self.__balance += amount
        return f"You have deposited Ghs{amount}. ur new balance is {self.__balance} "

    def withdraw(self,amount,pin):
        if hasattr(self,"_BankAccount__locked") and self._BankAccount__locked:
            return "Account has been locked"
        if pin != self.__pin:
            return "wrong pin"
        if amount > self.__balance:
            return "Insufficient balance"
        self.__balance -= amount
        return f"Ghs {amount} had been withdrawn. ur balance is {self.__balance}"



bank = BankAccount('simon',2344)
# print(bank.check_mee("john"))
#print(bank.lock_acc())
# print(bank.change_pin(2344,8888))
# print(bank._BankAccount__pin)
print(bank.deposit(1000))
print(bank.withdraw(50,2344))

class User:
    def __init__(self,username,age):
        self.username = username
        self.__age = age
        self.__active = True

    def get_age(self):
        return self.__age
    def set_age(self,newage):
        self.__age = newage
        return f'ur new age is {self.__age}'

    def deactivate(self):
        self.__active = False
        return "Account has been deactivated"
    def can_register(self):
        return self.__age >= 18 and self.__active

    def verify_identity(self,input_name):
        if self.username == input_name:
            print(f"you are welcome {self.username}")
            return True
        else:
            print("Access denied, ur name does not not match")




user = User("simon",20)

print(user.get_age())
print(user.set_age(23))
print(user.deactivate())
print(user.can_register())
print(user.verify_identity("simon"))

class Voter:
    def __init__(self,id,name,age):
        self.id = id
        self.name = name
        self.age = age
        self.__has_vote = False
        self.__voted_for = None

    def can_vote(self):
        if self.age >= 18 and not self.__has_vote:
            return "You can vote"

    def vote(self,candidate):
        if self.age < 18:
            return "you are not eligible to vote"
        if self.__has_vote:
            return "You have voted already"
        self.__voted_for = candidate
        self.__has_vote = True
        return f"{self.name} voted for {candidate}"

    def get_vote_info(self):
        if self.__has_vote:
            return f"You voted for {self.__voted_for}"
        else:
            return "you have not voted yet."
class VoteSystem:
    def __init__(self):
        self.voters = {}
        self.results = {}

    def register_voter(self,name,id,age):
        if id in self.voters:
            return "Voter already exists"
        voter = Voter(id,name,age)
        return f"Voter {name} registered successfully"

    def cast_vote(self,id,candidate):
        if id not in self.voters:
            return "voter not found"

        voter = self.voters[id]
        result = voter.vote(candidate)

        if "vote for" in result:
            if candidate in self.results:
                self.results[candidate] += 1
            else:
                self.results[candidate] = 1

        return  result

    def get_results(self):
        return self.results

v1=Voter(123,"ama",20)
print(v1.can_vote())
print(v1.vote("John"))
print(v1.vote("Joe"))
print(v1.get_vote_info())


