class Player:

    def __init__(self, name, lvl, exp, health, max_mana, magic_dmg, defense,speed):
        self.name = name
        self.lvl = lvl
        self.exp = exp
        self.health = health
        self.max_mana = max_mana
        self.mana = max_mana
        self.damage = magic_dmg
        self.defense = defense
        self.speed = speed
        self.inventory = {"Health Potion": 0,
                          "Strength Potion": 0,
                          "Defense Potion": 0, 
                          "Speed Potion": 0, 
                          "Magic Robe": 0, 
                          "Chainmail Armor": 0, 
                          "Full Plate Armor": 0}    

    def attack(self, entity):
        if self.mana > 0:
            self.mana -= 1
            if (self.damage - entity.defense) > 0:
                entity.health -= (self.damage - entity.defense)

    def increase_defense(self):
        if self.mana > 0:
            self.mana -= 1
            self.defense += 2

    def increase_attack(self):
        self.damage += 1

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
                
player = Player(name = "", lvl=1,exp=0, health=100, max_mana=10, magic_dmg=15, defense=5, speed=7)


class Monster:

    def __init__(self, name, lvl, exp, health, dmg, defense, speed):
        self.name = name
        self.lvl = lvl
        self.exp = exp
        self.health = health
        self.max_health = health
        self.damage = dmg
        self.defense = defense
        self.speed = speed    

    def attack(self, entity):
        if (self.damage - entity.defense) > 0:
            entity.health -= (self.damage - entity.defense)

    def increase_defense(self):
        self.defense += 1

    def increase_attack(self):
        self.damage += 1

slime=  Monster(name="Slime", lvl=1,exp=5, health=30, dmg=15, defense=3, speed=5)
goblin=  Monster(name="Goblin", lvl=5,exp=10, health=50, dmg=25, defense=10, speed=10)


class Potion:

    def __init__(self, name, effect, power, uses):
        self.name = name
        self.effect= effect
        self.power= power
        self.uses= uses

    def use(self):
        if self.uses <=0:
            print (f"Sorry, you don't have enough of {self.name}")
            return

        if self.effect == "health":
            player.health += self.power
        elif self.effect == "strength":
            player.damage += self.power
        elif self.effect == "defense":
            player.defense += self.power
        elif self.effect == "speed":
            player.speed += self.power
            
        self.uses -= 1

health_pot= Potion("Health Potion", "health", 35, 1)
strength_pot= Potion("Strength Potion", "strength",10,1)
defense_pot= Potion("Defense Potion", "defense",10,1)
speed_pot= Potion("Speed Potion", "speed",10,1)


class Armor:
    def __init__(self, name, effect, debuff, bonus,lvl):
        self.name = name
        self.effect= effect
        self.debuff= debuff
        self.bonus= bonus
        self.lvl= lvl

    def wearing_armor(self):
        if self.equipped:
            return
        
        if self.lvl > player.lvl:
            player.defense -= self.debuff
        elif self.effect == "magic":
            player.mana += self.bonus
        elif self.effect == "defense":
            player.defense += self.bonus

        self.equipped = True

    def take_off(self):
        if not self.equipped:
            return
        if self.lvl > player.lvl:
                player.defense += self.debuff
        elif self.effect == "magic":
            player.mana -= self.bonus
        elif self.effect == "defense":
            player.defense -= self.bonus

        self.equipped = False
        
robe=Armor("Magic Robe", "magic", 0, 5, 0)
chain=Armor("Chainmail Armor", "defense", 2, 5, 3)
plate=Armor("Full Plate Armor", "defense", 5, 10, 5)

class Battlelog:
    def __init__(self, pname, player, enemy):
        self.pname = pname
        self.player = player
        self.enemy = enemy
        self.ename = enemy.name

    def __call__(self, action):
        messages = {
            "pspeed": f"{self.pname}'s speed is greater!",
            "espeed": f"{self.ename}'s speed is greater!",
            "pattack": f"{self.pname} attacks!",
            "eattack": f"{self.ename} attacks!",
            "phealth": f"{self.pname}'s Health: {self.player.health}",
            "ehealth": f"{self.ename}'s Health: {self.enemy.health}",
            "pdefup": f"{self.pname}'s Defense increases!",
            "edefup": f"{self.ename}'s Defense increases!",
            "pdef": f"{self.pname}'s Defense: {self.player.defense}",
            "edef": f"{self.ename}'s Defense: {self.enemy.defense}",
        }
        if action in messages:
            print(messages[action])