from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina()

# 🌍 Environment
Sky()
floor = Entity(model='plane', collider='box', scale=64, texture='grass')

# 🧍 Player
player = FirstPersonController()
mouse.locked = True
mouse.visible = False

# 🔫 Gun
gun = Entity(
    parent=camera.ui,
    model='cube',
    color=color.dark_gray,
    scale=(0.3,0.15,1),
    position=(0.6,-0.4)
)

gun_barrel = Entity(
    parent=gun,
    model='cube',
    color=color.black,
    scale=(0.2,0.2,1.5),
    position=(0,0,0.75)
)

# ❤️ UI
player_health = 100
health_text = Text(text='Health: 100', position=(-0.85,0.45), scale=2)

score = 0
score_text = Text(text='Score: 0', position=(0.7,0.45), scale=2)

# 👾 Enemies
enemies = []

for i in range(5):
    enemy = Entity(
        model='cube',
        color=color.red,
        scale=(1,2,1),
        position=(random.randint(-10,10),1,random.randint(10,25)),
        collider='box'
    )
    enemy.health = 100
    enemies.append(enemy)

# 🎯 Score update
def update_score():
    global score
    score += 1
    score_text.text = f'Score: {score}'

# 🔫 Shooting
def shoot():
    # flash effect
    flash = Entity(model='sphere', color=color.yellow, scale=0.2, position=gun.world_position)
    destroy(flash, delay=0.05)

    hit_info = raycast(camera.world_position, camera.forward, distance=30)

    if hit_info.hit:
        if hasattr(hit_info.entity, 'health'):
            hit_info.entity.health -= 25

            if hit_info.entity.health <= 0:
                enemies.remove(hit_info.entity)
                destroy(hit_info.entity)
                update_score()

# 🎮 Controls
def input(key):
    if key == 'left mouse down':
        shoot()

# 🧠 Game loop
def update():
    global player_health

    for enemy in enemies:
        if enemy:
            enemy.look_at(player)
            enemy.position += enemy.forward * time.dt * 1.5

            # attack player
            if distance(enemy, player) < 2:
                player_health -= 10 * time.dt
                health_text.text = f'Health: {int(player_health)}'

                if player_health <= 0:
                    Text(text="GAME OVER", scale=3, origin=(0,0), color=color.red)
                    application.pause()

app.run()