import keyboard
import time
import os
import random

# Game grid size
width = 20
height = 10

# Player and game state
count = 0
player_x, player_y = 0, 0
bomb_x, bomb_y = random.randint(0, 19), random.randint(0, 9)
item_x, item_y = random.randint(0, 19), random.randint(0, 9)
enemy_x, enemy_y = random.randint(3, 19), random.randint(4, 9)
has_died = False
caught = False
enemy_time = 0

def draw_grid():
    # Draw the current game state on the terminal using ANSI codes.
    print("\033[?25l\033[H", end="")  # Hide cursor + move to top left
    print("🧱" * 23)
    for y in range(height):
        row = ''
        for x in range(width):
            if (x, y) == (player_x, player_y):
                row += '💀' if has_died else '🐱'
            elif (x, y) == (item_x, item_y):
                row += '🧶'
            elif (x, y) == (enemy_x, enemy_y):
                row += '😈'
            else:
                row += '  '
        print("🚧 " + row + " 🚧")
    print("🧱" * 23)
    print(f"                Score: 🧶 x {count}")

def respawn_item():
    #Place the yarn ball in a new location that isn't a bomb.
    global item_x, item_y
    while True:
        x, y = random.randint(0, 19), random.randint(0, 9)
        if (x, y) != (bomb_x, bomb_y):
            item_x, item_y = x, y
            break

def movement():
    # Move the player based on  key presses.
    global player_x, player_y
    moved = False
    if keyboard.is_pressed('w') and player_y > 0:
        player_y -= 1
        moved = True
    elif keyboard.is_pressed('s') and player_y < height - 1:
        player_y += 1
        moved = True
    elif keyboard.is_pressed('a') and player_x > 0:
        player_x -= 1
        moved = True
    elif keyboard.is_pressed('d') and player_x < width - 1:
        player_x += 1
        moved = True
    return moved

def move_enemy():
    # Move the enemy toward the player with a bit of randomness.
    global enemy_x, enemy_y
    right, left, up, down = False, False, False, False

    if enemy_x < player_x: right = True
    elif enemy_x > player_x: left = True
    if enemy_y < player_y: down = True
    elif enemy_y > player_y: up = True

    if left and up:
        if random.choice([True, False]) and enemy_x > 0:
            enemy_x -= 1
        elif enemy_y > 0:
            enemy_y -= 1
    elif left and down:
        if random.choice([True, False]) and enemy_x > 0:
            enemy_x -= 1
        elif enemy_y < height - 1:
            enemy_y += 1
    elif right and up:
        if random.choice([True, False]) and enemy_x < width - 1:
            enemy_x += 1
        elif enemy_y > 0:
            enemy_y -= 1
    elif right and down:
        if random.choice([True, False]) and enemy_x < width - 1:
            enemy_x += 1
        elif enemy_y < height - 1:
            enemy_y += 1
    else:
        if left and enemy_x > 0:
            enemy_x -= 1
        elif right and enemy_x < width - 1:
            enemy_x += 1
        elif up and enemy_y > 0:
            enemy_y -= 1
        elif down and enemy_y < height - 1:
            enemy_y += 1

def reset_game():
    # Reset game state when restarting after death
    global count, player_x, player_y, bomb_x, bomb_y, item_x, item_y, enemy_x, enemy_y
    global has_died, caught, enemy_time
    
    count = 0
    player_x, player_y = 0, 0
    bomb_x, bomb_y = random.randint(0, 19), random.randint(0, 9)
    item_x, item_y = random.randint(0, 19), random.randint(0, 9)
    enemy_x, enemy_y = random.randint(3, 19), random.randint(4, 9)
    has_died = False
    caught = False
    enemy_time = 0

def main():
    # Main game loop.
    global player_x, player_y, bomb_x, bomb_y, item_x, item_y, enemy_x, enemy_y
    global has_died, caught, count, enemy_time

    while True:
        # Exit if 'x' is pressed
        if keyboard.is_pressed('x'):
            print("\nGame Exited!")
            break

        movement()

        # Enemy moves every other frame
        if enemy_time == 2:
            move_enemy()
            enemy_time = 0
        else:
            enemy_time += 1

        # Collisions
        if (player_x, player_y) == (bomb_x, bomb_y):
            has_died = True
        if (player_x, player_y) == (enemy_x, enemy_y):
            has_died = True
            caught = True

        # Yarn collection
        if (player_x, player_y) == (item_x, item_y):
            count += 1
            respawn_item()

        # Draw the grid every frame
        draw_grid()

        # Handle game over
        if has_died:
            os.system('cls')
            draw_grid()
            if caught:
                print("\nThe enemy caught you!")
            else:
                print("Died to the bomb!")
            print("\nGame Over!")
            if input("\nTo restart press r. To exit press X: ") == "r":
                reset_game()
                continue
            else:
                break

        time.sleep(0.125)

# Start game
os.system("cls")
main()

# i miss her 💖
# À la chefèrd 