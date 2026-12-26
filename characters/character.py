class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.__health = health
        self.attack_power = attack_power
        
    def take_damage(self, damage):
        self.__health -= damage
        if self.__health < 0 :
            self.__health = 0
            
    def is_alive(self):
        return self.__health > 0
        
    
    def show_stats(self):
        print(f"name : {self.name}")
        print(f"health : {self.__health}")
        print(f"attack power : {self.attack_power}")