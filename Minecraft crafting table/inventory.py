class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, item, quantity=1):
        if item in self.items:
            self.items[item] += quantity
        else:
            self.items[item] = quantity

    def remove_item(self, item, quantity=1):
        if item in self.items and self.items[item] >= quantity:
            self.items[item] -= quantity
            if self.items[item] == 0:
                del self.items[item]
            return True
        else:
            return False

    def has_item(self, item, quantity=1):
        return item in self.items and self.items[item] >= quantity

    def display_inventory(self):
        print("Inventory:")
        if not self.items:
            print("Empty")
        else:
            for item, quantity in self.items.items():
                print(f"- {item}: {quantity}")