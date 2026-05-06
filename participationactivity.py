class CoffeeOrder:
    def __init__(self, size, drink_type):
        self.size = size
        self.drink_type = drink_type
    
    def describe_order(self):
        return f"{self.size} {self.drink_type}"

order1 = CoffeeOrder ("Medium", "Latte")
print(order1.describe_order())