from random import randint

class Entity:

    def __init(self, name, level=1, health=100, stamina=20, damage=5, defense=3, speed=10, target=None):
        self.startup = True
        self.name = name
        self.target = target
        self.level = level
        self.max_health = health
        self.current_health = health
        self.max_stamina = stamina
        self.current_stamina = stamina
        self.damage = damage
        self.defense = defense
        self.speed = speed
        self.current_speed = 0
        self.possible_moves = {"rest": self.rest(), 
                             "restore_health": self.restore_health(), 
                             "increase_attack": self.increase_attack(), 
                             "increase_defense": self.increase_defense(), 
                             "increase_speed": self.increase_speed(), 
                             "attack": self.attack()}
        self.startup = False

    def rest(self):
        if self.startup == True:
            return
        self.current_stamina += (self.max_stamina // 5) # Always restores current stamina by 20% of the max (rounded down)
        if self.current_stamina > self.max_stamina:
            self.current_stamina = self.max_stamina
        print(f"{self.name} successfully rested, and part of their energy came back!")

    def restore_health(self):
        if self.startup == True:
            return
        if self.current_stamina > 3:
            self.current_health += (self.max_health // 5)
            if self.current_health > self.max_health:
                self.current_health = self.max_health
        else:
            print(f"{self.name} doesn't have enough stamina to heal")
    
    def increase_attack(self):
        if self.startup == True:
            return
        if self.current_stamina > 1:
            self.damage += 3
            self.current_stamina -= 1
        else:
            print(f"{self.name} doesn't have enough stamina to increase attack")

    def increase_defense(self):
        if self.startup == True:
            return
        if self.current_stamina > 1:
            self.defense += 3
            self.current_stamina -= 1
        else:
            print(f"{self.name} doesn't have enough stamina to increase defense")

    def increase_speed(self):
        if self.startup == True:
            return
        if self.stamina > 5:
            self.speed += 3
        else:
            print(f"{self.name} doesn't have enough stamina to increase its speed")

    def attack(self):
        if self.startup == True:
            return
        entity = self.target
        if (self.damage - entity.defense) > 0:
            entity.health -= (self.damage - entity.defense)

    def use_turn(self):
        if self.startup == True:
            return
        choice = self.possible_moves[randint(0, len(self.possible_moves)-1)]
        if choice == "rest":
            self.rest()
        elif choice == "restore_health":
            self.restore_health()
        elif choice == "increase_attack":
            self.increase_attack()
        elif choice == "increase_defense":
            self.increase_defense()
        elif choice == "increase_speed":
            self.increase_speed()
        elif choice == "attack":
            self.attack()

    def check_turn(self, round_threshold):
        if self.startup == True:
            return
        if self.current_speed > round_threshold:
            self.current_speed %= round_threshold
            return True
        else:
            self.current_speed += self.speed
            return False



class Player(Entity):

    def __init__(self, name, level=1, exp=0, health=100, stamina=20, mana=30, damage=7, defense=5, speed=10, target=None):
        super().__init__(name, level, health, stamina, damage, defense, speed, target)
        self.max_mana = mana
        self.exp = exp
        self.exp_threshold = self.level * 100
        self.inventory = {}
        self.possible_moves.append("weaken", "intimidate", "slow")

    def weaken(self):
        entity = self.target
        if self.current_stamina > 5:
            entity.defense -= 3
            self.current_stamina -= 5
        else:
            print(f"{self.name} doesn't have enough stamina to decrease {entity.name}'s defense")

    def intimidate(self):
        entity = self.target
        if self.current_stamina > 5:
            entity.damage -= 3
            self.current_stamina -= 5
        else:
            print(f"{self.name} doesn't have enough stamina to decrease {entity.name}'s damage")

    def slow(self):
        entity = self.target
        if self.stamina > 7:
            entity.speed -= 3
            self.current_stamina -= 7
            if entity.speed < 1:
                entity.speed = 1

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

    def use_turn(self):
        choice = input("What action would you like to perform?\n").lower()
        while choice not in self.possible_moves:
            if choice == "/help" or choice == "help":
                print(f"These are your possible moves, please choose one and type it out:\n{self.possible_moves}")
            else:
                print("Invalid move, try again")
            choice = input("What action would you like to perform?\n").lower()

        if choice == "rest":
            self.rest()
        elif choice == "restore health":
            self.restore_health()
        elif choice == "increase attack":
            self.increase_attack()
        elif choice == "increase defense":
            self.increase_defense
        elif choice == "increase speed":
            self.increase_speed()
        elif choice == "attack":
            self.attack()
        elif choice == "weaken":
            self.weaken()
        elif choice == "intimidate":
            self.intimidate()
        elif choice == "slow":
            self.slow()

class Monster(Entity):

    def __init__(self, name, level, health, stamina, damage, defense, speed, exp_value=5):
        super().__init__(name, level, health, stamina, damage, defense, speed)
        self.exp = exp_value

slime=  Monster(name="Slime", level=1, health=30, stamina=15, damage=15, defense=3, speed=5, exp_value=5)
goblin=  Monster(name="Goblin", level=5, health=50, stamina=45, damage=25, defense=10, speed=10, exp_value=15)

class Potion:

    def __init__(self, name, effect, power, uses):
        self.name = name
        self.effect= effect
        self.power= power
        self.uses= uses

    def use(self, entity: Entity):
        if self.uses <=0:
            print (f"{entity.name} doesn't have enough of {self.name}")
            return

        if self.effect == "health":
            entity.health += self.power
        elif self.effect == "strength":
            entity.damage += self.power
        elif self.effect == "defense":
            entity.defense += self.power
        elif self.effect == "speed":
            entity.speed += self.power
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

    def wearing_armor(self, entity: Entity):
        if self.equipped:
            return
        
        if self.lvl > entity.lvl:
            entity.defense -= self.debuff
        elif self.effect == "magic":
            entity.mana += self.bonus
        elif self.effect == "defense":
            entity.defense += self.bonus

        self.equipped = True

    def take_off(self, entity):
        if not self.equipped:
            return
        if self.lvl > entity.lvl:
                entity.defense += self.debuff
        elif self.effect == "magic":
            entity.mana -= self.bonus
        elif self.effect == "defense":
            entity.defense -= self.bonus

        self.equipped = False
        
robe=Armor("Magic Robe", "magic", 0, 5, 0)
chain=Armor("Chain Mail Armor", "defense", 2, 5, 3)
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