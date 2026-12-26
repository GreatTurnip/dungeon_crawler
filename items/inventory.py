class Inventory:
    def __init__(self):
        self.items = []
        
    def add_item(self, item):
        self.items.append(item)
        print(f"{item.name} added to inventory")
        
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"{item.name} removed from inventory!")
            
    def show_inventory(self):
        if not self.items:
            print("inventory is empty")
            return
        
        for item in self.items:
            print(item.name)
            
        