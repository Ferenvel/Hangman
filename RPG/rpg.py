import sys
import entities
import random
import pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

run = True

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.update()

pygame.quit()
sys.exit()


def enemy_decision():
    return random.randint(1,2)

def get_enemy():
    enemies = (entities.slime, entities.goblin)
    return random.choice(enemies)

def divider():
    print("====================================")



def round(pname, player, enemy, log):
    choice = input("Would you like to Attack(A), Use Item(S) or Defend(D)?: ").upper()
    if choice == "A":
        print(f"{pname} chose to attack.")
        divider()
        if player.speed > enemy.speed:
            log("pspeed")
            log("pattack")
            player.attack(enemy)
            log("ehealth")
            divider()           
            if enemy_decision() == 1:
                print("Enemy chose to attack!")
                divider()               
                log("eattack")
                enemy.attack(player) 
                log("phealth")  
                divider()            
            elif enemy_decision() == 2:
                print("Enemy chose to defend")
                divider()
                log("edefup")
                enemy.increase_defense()
                print("")
        else:
            log("espeed")
            if enemy_decision() == 1:
                log("eattack")
                enemy.attack(player)
                log("phealth")
                divider()
                log("pattack")
                divider()
                player.attack(enemy)
            elif enemy_decision() == 2:
                log("edefup")
                divider()
                enemy.increase_defense()
                log("pattack")
                divider()
                player.attack(enemy)               
    elif choice == "D":
        print(f"{pname} chose to defend.")
        divider()
        if player.speed > enemy.speed:
            log("pspeed")
            log("pdefup")
            player.increase_defense()
            log("pdef")
            divider()
            if enemy_decision() == 1:
                log("eattack")
                enemy.attack(player)
                log("phealth")
                divider()
            elif enemy_decision() == 2:
                log("edefup")
                divider()
                enemy.increase_defense()
        else:
            if enemy_decision() == 1:
                log("eattack")
                enemy.attack(player)
                log("phealth")
                divider()
                log("pdefup")
                player.increase_defense()
                log("pdef")
                divider()
            elif enemy_decision() == 2:
                print("Enemy's defense increases!")
                divider()
                enemy.increase_defense()
                log("pdefup")
                player.increase_defense()
                log("pdef")
                divider()
    elif choice == "S":
        print("Which item would you like to use?\nEnter first word.")
        item = input(f"{player.inventory} ").lower()
        print(f"{pname} used {item.name}!")
        player.use_item(item)
        log("phealth")
        
        
def main():
    while True:
        pname = input("Enter player name: ")
        if pname.isalpha():
            break
    player = entities.player
    enemy = get_enemy()
    log = entities.Battlelog(pname, player, enemy)

    while True:
        if player.health <= 0:
            print("GAME OVER!")
            break
        elif player.mana <= 0:
            print("GAME OVER! You ran out of Mana!")
            break
        round(pname, player, enemy, log)
        print(f"{pname}'s Mana: {player.mana}")
        if enemy.health <= 0:
            print("ENEMY DEFEATED - YOU WIN!")
            break
main()
        
