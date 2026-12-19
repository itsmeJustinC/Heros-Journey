import random
import os

player_health = 10
enemy_health = 10
player_damage = 2
enemy_damage = 2
width = 40
inner_width = 40 - 4


beats = {
    "r": "s",
    "s": "p",
    "p": "r"
}

def print_status(player_health, enemy_health):
    health_status = f"""{'#'*width}
# {f'Player Health: {player_health}' :<{inner_width}} #
# {f'Enemy Health: {enemy_health}' :<{inner_width}} #
{'#'*width}"""

    print(health_status)

def print_player_death():
    string_builder = f"""{'#'*width}
# {f'The Enemy Wins!!!' :<{inner_width}} #
{'#'*width}"""
    
    print(string_builder)

def print_enemy_death():
    string_builder = f"""{'#'*width}
# {f'The Player Wins!!!' :<{inner_width}} #
# {'#'*width}"""
    
    print(string_builder)


os.system("cls")
print_status(player_health, enemy_health)
print()
print("Rock, Paper or Scissors?")
player_choice_full = input(">>> ")
player_choice = player_choice_full[0]

while True:
    if player_choice_full == "r":
        player_choice_full = "rock"
    if player_choice_full == "s":
        player_choice_full = "scissors"
    if player_choice_full == "p":
            player_choice_full = "paper"

    enemy_choice_full = random.choice(["rock", "paper", "scissors"])
    enemy_choice = enemy_choice_full[0]

    player_wins = beats[player_choice] == enemy_choice
    tie = enemy_choice == player_choice

    os.system("cls")
    print(f"Player: {player_choice_full} Enemy: {enemy_choice_full}")
    if tie:
        print("It's a tie")
        player_health -= enemy_damage // 2
        enemy_health -= player_damage // 2
    elif player_wins:
        print("winner: Player")
        enemy_health -= player_damage
    else:
        print("winner: Enemy")
        player_health -= enemy_damage

    if player_health <= 0:
        print_player_death()
        break
    elif enemy_health <= 0:
        print_enemy_death()
        break


    print_status(player_health, enemy_health)

    print("Rock, Paper or Scissors?")
    player_choice_full = input(">>> ")
    player_choice = player_choice_full[0]
