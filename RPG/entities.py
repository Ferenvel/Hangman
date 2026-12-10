class Player(name="", lvl=1, health=10, mana=10, magic_dmg=5, defense=5, speed=7):

    def __init__(self, name, lvl, health, mana, magic_dmg, defense,speed):
        self.name = name
        self.lvl = lvl
        self.health = health
        self.mana = mana
        self.magic_dmg = magic_dmg
        self.defense = defense
        self.speed = speed
        self.inventory = []

class Slime(name="Slime", lvl=1, health= 10, dmg= 3, defense= 3, speed= 5):

    def __init__(self, name, lvl, health, dmg, defense, speed):
        self.name = name
        self.lvl = lvl
        self.health = health
        self.dmg = dmg
        self.defense = defense
        self.speed = speed