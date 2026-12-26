class Room:
    def __init__(self, name , description):
        self.name = name
        self.description = description
        self.monsters = []
        self.items = []
        
    def add_monster(self, monster):
        self.monsters.append(monster)
        
    def add_item(self, item):
        self.items.append(item)
        
    def explore(self):
        print(f"you entered : {self.name}")
        print(self.description)
        
        if self.monsters:
            print("Monsters:")
            for monster in self.monsters:
                print(f"- {monster.name}")
                
        if self.items:
            print("Items:")
            for item in self.items:
                print(f"- {item.name}")
                
class Dungeon:
    def __init__(self):
        self.rooms = {}
        self.current_room = None
        
    def add_room(self, room):
        self.rooms[room.name] = room
        
    def enter_room(self, room_name):
        if room_name in self.rooms:
            self.current_room = self.rooms[room_name]
            self.current_room.explore()
            
        else: print("room not found!")