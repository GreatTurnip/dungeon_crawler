from characters.character import Character

class Monster(Character):
    def __init__(self, name, health, attack_power, xp_reward):
        super().__init__(name, health, attack_power)
        self.xp_reward = xp_reward
        
    def attack(self, target):
        print(f"{self.name} attacks {target.name}")
        target.take_damage(self.attack_power)