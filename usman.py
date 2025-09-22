import random
import time

player_hp = 100
enemy_hp = 100
actions = ["удар кулаком", "магический пинок", "кричать громко", "бросить тапок", "танцевать противника до смерти"]

def print_slow(text, delay=0.04):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def player_turn():
    global enemy_hp
    action = random.choice(actions)
    damage = random.randint(5, 30)
    print_slow(f"Ты решил: {action.upper()}!")
    print_slow(f"Это нанесло {damage} урона врагу.")
    enemy_hp -= damage

def enemy_turn():
    global player_hp
    moves = ["взрыв смеха", "лазерный взгляд", "нападение логикой", "использует баг в игре"]
    move = random.choice(moves)
    damage = random.randint(5, 25)
    print_slow(f"Враг использует: {move.upper()}!")
    print_slow(f"Ты получил {damage} урона.")
    player_hp -= damage

def game_loop():
    round_number = 1
    print_slow("⚔️ Добро пожаловать в Битву с Генератором Хаоса ⚔️")
    time.sleep(1)
    while player_hp > 0 and enemy_hp > 0:
        print_slow(f"\n🔁 Раунд {round_number}")
        print_slow(f"Твои HP: {player_hp} | Враг HP: {enemy_hp}")
        input("Нажми Enter, чтобы атаковать...")
        player_turn()
        if enemy_hp <= 0:
            break
        time.sleep(1)
        enemy_turn()
        round_number += 1
        time.sleep(1)

    if player_hp <= 0 and enemy_hp <= 0:
        print_slow("\n🤯 Оба вы погибли. Это ничья!")
    elif player_hp <= 0:
        print_slow("\n💀 Ты проиграл. Враг торжествует!")
    else:
        print_slow("\n🏆 Победа! Генератор хаоса повержен!")

game_loop()
