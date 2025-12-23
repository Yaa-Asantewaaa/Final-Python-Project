class Bale:
    def __init__(self, bale_id, category, grade, price):
        self.bale_id = bale_id
        self.category = category
        self.grade = grade
        self.price = price
        self.break_even_price = self.calculate_break_even_price()

    def break_even_price(self):
        return self.price * 1.2