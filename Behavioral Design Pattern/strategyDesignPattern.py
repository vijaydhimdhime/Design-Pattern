class DiscountStrategy:
    def apply_discount(self, amount):
        pass

class NoDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount

class RegularDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount * .95

class PremiumDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount * 0.90

class ShoppingCart:
    def __init__(self, strategy):
        self.strategy = strategy

    def checkout(self, amount):
        final_price = self.strategy.apply_discount(amount)
        print("Final Price:", final_price)
amount = 1000
cart = ShoppingCart(PremiumDiscount())
cart.checkout(amount)