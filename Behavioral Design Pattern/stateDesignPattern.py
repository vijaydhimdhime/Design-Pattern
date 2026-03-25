class ATMState:
    def insert_card(self):
        pass

    def withdraw(self):
        pass


# 🔴 State 1: No Card
class NoCard(ATMState):
    def insert_card(self):
        print("Card inserted")
        return HasCard()

    def withdraw(self):
        print("Insert card first!")


# 🟢 State 2: Has Card
class HasCard(ATMState):
    def insert_card(self):
        print("Card already inserted")

    def withdraw(self):
        print("Money withdrawn")


# 🔷 Context Class
class ATM:
    def __init__(self):
        self.state = NoCard()   # default state

    def insert_card(self):
        new_state = self.state.insert_card()
        if new_state:
            self.state = new_state

    def withdraw(self):
        self.state.withdraw()

atm = ATM()

atm.withdraw()
# Output: Insert card first!

atm.insert_card()
# Output: Card inserted

atm.withdraw()
# Output: Money withdrawn