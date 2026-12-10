import entities
from random import randint

def enemy_decision():
    decision = randint(1,2)
    return decision
def round():
    aod = input("Would you like to Attack or Defend? (A / D): ").upper()
    player = entities.Player(pname)
    slime = entities.Slime("slime")
    if aod == "A":
        if player.speed > slime.speed:
            if player.damage - slime.defense > 0:
                slime.health -= (player.damage - slime.defense)
            if enemy_decision == 1:               
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
            elif enemy_decision == 2:
                slime.defense += 1
        else:
            if enemy_decision() == 1:
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
                if player.damage - slime.defense > 0:
                    slime.health -= (player.damage - slime.defense)
            elif enemy_decision() == 2:
                slime.defense += 1
                if player.damage - slime.defense > 0:
                    slime.health -= (player.damage - slime.defense)                
    elif aod == "D":
        if player.speed > slime.speed:
            player.defense += 3
            if enemy_decision == 1:
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
            elif enemy_decision == 2:
                slime.defense += 1
        else:
            if enemy_decision == 1:
                if slime.damage - player.defense > 0:
                    player.health -= (slime.damage - player.defense)
                player.defense += 3
            elif enemy_decision == 2:
                slime.defense += 1
                player.defense += 3
        
        
def main():
    while True:
        pname = input("Enter player name: ")
