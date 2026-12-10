import entities
import random

def divider():
    print("====================================")

def get_enemy():
    choice = random.choice(entities.slime, entities.goblin)
    
def round(pname, player, enemy, log):
    
        
        
def main():
    while True:
        pname = input("Enter player name: ")
        if pname.isalpha():
            break
    player = entities.Player()
    enemy = get_enemy()
    player.target = enemy
    enemy.target = player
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