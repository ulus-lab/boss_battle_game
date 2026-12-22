import random

player_hp = 100
boss_hp = 120
print("битва началась", "твое здоровье", player_hp, "здоровье босса", boss_hp)
while player_hp > 0 and boss_hp > 0:
    action = input("Выбери: 1 - атака, 2 - сильный удар, 3 - хил: ")
    if action == "1":
        damage = random.randint(15, 25)
        boss_hp = boss_hp - damage
        print("ты нанес урон", damage)
    elif action == "2":
        damage = random.randint(25, 50)
        boss_hp = boss_hp - damage
        print("ты нанес урон", damage)
    elif action == "3":
        heal = random.randint(10,30)
        player_hp = player_hp + heal
        print("здоровье восстановлено", heal)
    if boss_hp > 0:
        boss_damage = random.randint(10, 20)
        player_hp = player_hp - boss_damage
        print("урон босса", boss_damage)
    print( "твое здоровье", player_hp, "здоровье босса", boss_hp)
if player_hp > 0:
    print("победа, Босс повержен!")
else:
    print("ты проиграл!")



