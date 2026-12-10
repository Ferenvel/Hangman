class Player:

    name="", lvl=1, health=100, max_mana=10, magic_dmg=15, defense=5, speed=7

    def __init__(self, name, lvl, health, max_mana, magic_dmg, defense,speed):
        self.name = name
        self.lvl = lvl
        self.health = health
        self.max_mana = max_mana
        self.mana = max_mana
        self.damage = magic_dmg
        self.defense = defense
        self.speed = speed
        self.inventory = {}

    player = Player(name = "", lvl=1, health=100, max_mana=10, magic_dmg=15, defense=5, speed=7)

    def attack(self, entity):
        if self.mana > 0:
            self.mana -= 1
            if (self.damage - entity.defense) > 0:
                entity.health -= (self.damage - entity.defense)

    def increase_defense(self):
        self.defense += 2

    def increase_attack(self):
        self.attack += 1

    def regen_mana(self):
        if self.mana < self.max_mana:
            self.mana += 3
            if self.mana > self.max_mana:
                self.mana = self.max_mana

    def pick_up(self, item, count=1):
        if item in self.inventory:
            self.inventory[item] += count
        else:
            self.inventory[item] = count

    def use_item(self, item):
        if item in self.inventory:
            item.use()
            self.inventory[item] -= 1
        else:
            print(f"{item} not in {self.name}'s inventory")
            return -1

class Monster:

#(name="Slime", lvl=1, health= 10, dmg= 3, defense= 3, speed= 5)

    def __init__(self, name, lvl, health, dmg, defense, speed):
        self.name = name
        self.lvl = lvl
        self.health = health
        self.dmg = dmg
        self.defense = defense
        self.speed = speed

    def attack(self, entity):
        if (self.damage - entity.defense) > 0:
            entity.health -= (self.damage - entity.defense)

    def increase_defense(self):
        self.defense += 1

    def increase_attack(self):
        self.attack += 1

class Potion:
    def __init__(self, name, effect, power, uses):
        self.name = name
        self.effect= effect
        self.power= power
        self.uses= uses

health_pot= Potion("Health Potion", "health", 5, 1)