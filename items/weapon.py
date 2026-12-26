class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage
    
    def show_info(self):
        print(f"weapon : {self.name}")
        print(f"damage : {self.damage}")
        