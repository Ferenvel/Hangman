import entities
from random import randint

def enemy_decision():
    decision = randint(1,2)
    return decision

def round(pname, player, slime):
    aod = input("Would you like to Attack or Defend? (A / D): ").upper()
    if aod == "A":
        print(f"{pname} chose to attack.")
        if player.speed > slime.speed:
            print(f"{pname}'s speed is greater!")
            print(f"{pname} attacks.")
            player.attack(slime)
            if enemy_decision() == 1:               
                print("Enemy attacks!")
                slime.attack(player)                
            elif enemy_decision() == 2:
                print("Enemy's defense increases!")
                slime.increase_defense()
        else:
            print("Enemy's speed is greater!")
            if enemy_decision() == 1:
                print("Enemy attacks!")
                slime.attack(player)
                print(f"{pname} attacks!")
                player.attack(slime)
            elif enemy_decision() == 2:
                print("Enemy's defense increases!")
                slime.increase_defense()
                print(f"{pname} attacks!")
                player.attack(slime)               
    elif aod == "D":
        print(f"{pname} chose to defend.")
        if player.speed > slime.speed:
            print(f"{pname}'s speed is greater!")
            print(f"{pname}'s defense increases!")
            player.increase_defense()
            if enemy_decision() == 1:
                print("Enemy attacks!")
                slime.attack(player)
            elif enemy_decision() == 2:
                print("Enemy's defense increases!")
                slime.increase_defense()
        else:
            if enemy_decision() == 1:
                print("Enemy attacks!")
                slime.attack(player)
                print(f"{pname}'s defense increases!")
                player.increase_defense()
            elif enemy_decision() == 2:
                print("Enemy's defense increases!")
                slime.increase_defense()
                print(f"{pname}'s defense increases!")
                player.increase_defense()
        
        
def main():
    print(enemy_decision())
    while True:
        pname = input("Enter player name: ")
        if pname.isalpha():
            break
    player = entities.player
    slime = entities.slime
    
    while True:
        if player.health <= 0:
            print("GAME OVER!")
            break
        round(pname, player, slime)

main()
        
