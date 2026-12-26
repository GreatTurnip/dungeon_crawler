from characters.player import Player
from characters.monster import Monster

player = Player("Adib", 100, 20)
monster = Monster("Goblin", 50, 10, 25)

player.attack(monster)
monster.attack(player)

player.show_stats()
monster.show_stats()

player.defeat_monster(monster)