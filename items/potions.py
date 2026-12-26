class Potions:
    def __init__(self, name, healing_amount):
        self.name = name
        self.healing_amount = healing_amount
        
    def use(self, character):
        character.health += self.healing_amount
        
        if character.health > 100:
            character.health = 100
        
        print(f"{character.name} recovered {self.healing_amount} HP!")
      
      