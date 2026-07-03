class ProductManager:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    # Calculates the final price after applying a percentage discount
    def calculateDiscount(self, discount_percentage):
        return self.price * (1 - (discount_percentage / 100))