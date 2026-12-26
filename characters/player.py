from characters.character import Character
from items.weapon import Weapon
from items.inventory import Inventory

class Player(Character):
    
    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)
        self.experience = 0
        self.level = 1
        self.weapon = Weapon("Wooden sword", 5)
        self.inventory = Inventory()
        
    def gain_experience(self, amount):
        self.experience += amount
        print(f"{self.name} gained {amount} XP!")
        
    def attack(self, target):
        
        if not self.is_alive():
            print(f"{self.name} is dead and cannot attack")
            return
        
        if not target.is_alive():
            print(f"{target.name} is already dead")
            return
        
        print(f"{self.name} attacks {target.name}!")
        target.take_damage(self.attack_power + self.weapon.damage)
        
    def defeat_monster(self, monster):
        if not monster.is_alive():
            self.gain_experience(monster.xp_reward)
            print(f"{monster.name} defeated")
            
    def equip_method(self, weapon):
        self.weapon = weapon
        print(f"{self.name} equipped {weapon.name}")
        
    def use_item(self, item):
        if item in self.inventory.items:
            item.use(self)
            self.inventory.remove_item(item=item)
        else:
            print("item not found!")
            
    def explore(self, dungeon, room_name):
        dungeon.enter_room(room_name)
        
        room = dungeon.current_room
        
        if room.items:
            for item in room.items:
                self.use_item(item)
                
            room.items.clear()
            
    def fight_monsters(self, room):
        for monster in room.monsters:
            while monster.is_alive() and self.is_alive():
                self.attack(monster)
                
                if monster.is_alive():
                    monster.attack(self)
            
            if not self.is_alive():
                print("you died")
                return
            
            self.defeat_monster(monster=monster)