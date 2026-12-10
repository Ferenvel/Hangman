import entities
from random import randint

def enemy_decision():
    decision = randint(1,2)
    return decision

def round(pname):
    aod = input("Would you like to Attack or Defend? (A / D): ").upper()
    player = entities.Player(pname)
    slime = entities.Slime("slime")
    if aod == "A":
        if player.speed > slime.speed:
            player.attack(slime)
            if enemy_decision == 1:               
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
            elif enemy_decision == 2:
                slime.defense += 1
        else:
            if enemy_decision() == 1:
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
                player.attack(slime)
            elif enemy_decision() == 2:
                slime.defense += 1
                player.attack(slime)               
    elif aod == "D":
        if player.speed > slime.speed:
            player.increase_defense()
            if enemy_decision == 1:
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
            elif enemy_decision == 2:
                slime.defense += 1
        else:
            if enemy_decision == 1:
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
                player.increase_defense()
            elif enemy_decision == 2:
                slime.defense += 1
                player.increase_defense()
        
        
def main():
    while True:
        pname = input("Enter player name: ")
