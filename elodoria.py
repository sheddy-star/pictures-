import pygame
import random
import math
import sys

# ============================================================
# INITIAL SETUP
# ============================================================

pygame.init()

# ================= MUSIC =================
# Put gospel_music.mp3 in the same folder as this game file.
pygame.mixer.music.load("gospel_music.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

WIDTH = 1100
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Legends of Elodoria - Endless Battle")

clock = pygame.time.Clock()
FPS = 60


# ============================================================
# COLORS
# ============================================================


WHITE = (255, 255, 255)
BLACK = (10, 10, 15)
RED = (220, 50, 50)
GREEN = (50, 210, 80)
BLUE = (60, 130, 240)
YELLOW = (245, 210, 50)
PURPLE = (150, 60, 210)
ORANGE = (240, 130, 40)
CYAN = (50, 220, 220)
GRAY = (100, 100, 110)
DARK_GRAY = (35, 35, 45)
DARK_GREEN = (30, 90, 55)
BROWN = (100, 65, 35)
LIGHT_GREEN = (80, 150, 70)

# Character and weapon colors
SKIN = (225, 180, 140)
DARK_SKIN = (150, 95, 65)
STEEL = (170, 180, 195)
GOLD = (240, 190, 40)




# ============================================================
# FONTS
# ============================================================

font = pygame.font.Font(None, 30)
small_font = pygame.font.Font(None, 24)
big_font = pygame.font.Font(None, 60)
huge_font = pygame.font.Font(None, 85)


# ============================================================
# SETTINGS + START MENU
# ============================================================

main_menu = True
settings_open = False
settings_return_to_game = False

music_enabled = True
music_volume = 0.5
fullscreen = False


def apply_music_settings():
    if music_enabled:
        pygame.mixer.music.set_volume(music_volume)
    else:
        pygame.mixer.music.set_volume(0)


def toggle_fullscreen():
    global screen, fullscreen

    fullscreen = not fullscreen

    if fullscreen:
        screen = pygame.display.set_mode(
            (WIDTH, HEIGHT),
            pygame.FULLSCREEN
        )
    else:
        screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )


def draw_menu_button(rect, text, selected=False):
    fill_color = DARK_GRAY if not selected else BLUE
    pygame.draw.rect(screen, fill_color, rect)
    pygame.draw.rect(screen, WHITE, rect, 2)

    label = font.render(text, True, WHITE)
    screen.blit(
        label,
        (
            rect.centerx - label.get_width() // 2,
            rect.centery - label.get_height() // 2
        )
    )


def draw_main_menu():
    screen.fill(BLACK)

    title = huge_font.render(
        "LEGENDS OF ELODORIA",
        True,
        YELLOW
    )

    subtitle = big_font.render(
        "ENDLESS BATTLE",
        True,
        CYAN
    )

    screen.blit(
        title,
        (
            WIDTH // 2 - title.get_width() // 2,
            80
        )
    )

    screen.blit(
        subtitle,
        (
            WIDTH // 2 - subtitle.get_width() // 2,
            165
        )
    )

    play_button = pygame.Rect(
        WIDTH // 2 - 170,
        280,
        340,
        60
    )

    settings_button = pygame.Rect(
        WIDTH // 2 - 170,
        355,
        340,
        60
    )

    quit_button = pygame.Rect(
        WIDTH // 2 - 170,
        430,
        340,
        60
    )

    draw_menu_button(play_button, "PLAY GAME")
    draw_menu_button(settings_button, "SETTINGS")
    draw_menu_button(quit_button, "QUIT GAME")

    hint = small_font.render(
        "Choose SETTINGS before playing if you want to change your options.",
        True,
        WHITE
    )

    screen.blit(
        hint,
        (
            WIDTH // 2 - hint.get_width() // 2,
            540
        )
    )

    return play_button, settings_button, quit_button


def draw_settings_menu():
    screen.fill(BLACK)

    title = big_font.render(
        "SETTINGS",
        True,
        YELLOW
    )

    screen.blit(
        title,
        (
            WIDTH // 2 - title.get_width() // 2,
            60
        )
    )

    music_button = pygame.Rect(
        WIDTH // 2 - 190,
        180,
        380,
        55
    )

    volume_down_button = pygame.Rect(
        WIDTH // 2 - 190,
        255,
        70,
        50
    )

    volume_up_button = pygame.Rect(
        WIDTH // 2 + 120,
        255,
        70,
        50
    )

    fullscreen_button = pygame.Rect(
        WIDTH // 2 - 190,
        330,
        380,
        55
    )

    back_button = pygame.Rect(
        WIDTH // 2 - 190,
        550,
        380,
        55
    )

    draw_menu_button(
        music_button,
        f"Music: {'ON' if music_enabled else 'OFF'}"
    )

    draw_menu_button(
        volume_down_button,
        "-"
    )

    draw_menu_button(
        volume_up_button,
        "+"
    )

    volume_label = font.render(
        f"Music Volume: {int(music_volume * 100)}%",
        True,
        WHITE
    )

    screen.blit(
        volume_label,
        (
            WIDTH // 2 - volume_label.get_width() // 2,
            267
        )
    )

    draw_menu_button(
        fullscreen_button,
        f"Fullscreen: {'ON' if fullscreen else 'OFF'}"
    )

    controls_title = small_font.render(
        "CONTROLS",
        True,
        CYAN
    )

    screen.blit(
        controls_title,
        (
            WIDTH // 2 - controls_title.get_width() // 2,
            405
        )
    )

    controls = [
        "WASD / Arrows = Move",
        "Mouse = Aim / Shoot",
        "SHIFT = Sprint",
        "E = Special   B = Bomb",
        "R = Reload   1-5 = Weapons"
    ]

    y = 435

    for control in controls:
        label = small_font.render(
            control,
            True,
            WHITE
        )

        screen.blit(
            label,
            (
                WIDTH // 2 - label.get_width() // 2,
                y
            )
        )

        y += 22

    draw_menu_button(
        back_button,
        "BACK"
    )

    return (
        music_button,
        volume_down_button,
        volume_up_button,
        fullscreen_button,
        back_button
    )


def open_settings(return_to_game=False):
    global settings_open, settings_return_to_game, mouse_held, main_menu

    settings_open = True
    settings_return_to_game = return_to_game
    mouse_held = False

    # When Settings is opened from the start menu, hide the start menu
    # so the Settings screen can actually be displayed.
    if not return_to_game:
        main_menu = False


def close_settings():
    global settings_open, mouse_held, main_menu

    settings_open = False
    mouse_held = False
    apply_music_settings()

    # If Settings was opened before starting the game,
    # return to the main menu when Back is pressed.
    if not settings_return_to_game:
        main_menu = True


apply_music_settings()


# ============================================================
# TACTICAL MAP
# ============================================================

# Solid walls/buildings. The player, enemies and bullets cannot pass through them.
# Buildings have door openings, so the player can move around the whole map.
MAP_WALLS = [
    # Building 1
    pygame.Rect(260, 320, 75, 28), pygame.Rect(375, 320, 75, 28),
    pygame.Rect(260, 320, 28, 55), pygame.Rect(260, 410, 28, 55),
    pygame.Rect(422, 320, 28, 145),
    pygame.Rect(260, 437, 70, 28), pygame.Rect(370, 437, 80, 28),

    # Building 2
    pygame.Rect(520, 365, 80, 28), pygame.Rect(650, 365, 80, 28),
    pygame.Rect(520, 365, 28, 125), pygame.Rect(702, 365, 28, 55),
    pygame.Rect(702, 455, 28, 35),

    # Building 3
    pygame.Rect(300, 540, 75, 28), pygame.Rect(415, 540, 75, 28),
    pygame.Rect(300, 540, 28, 100), pygame.Rect(462, 540, 28, 45),
    pygame.Rect(462, 605, 28, 35),

    # Building 4
    pygame.Rect(760, 515, 75, 28), pygame.Rect(875, 515, 95, 28),
    pygame.Rect(760, 515, 28, 105), pygame.Rect(942, 515, 28, 45),
    pygame.Rect(942, 600, 28, 20),
]

MAP_COVER = [
    pygame.Rect(150, 330, 65, 28),
    pygame.Rect(175, 560, 70, 28),
    pygame.Rect(520, 570, 65, 28),
    pygame.Rect(700, 300, 65, 28),
    pygame.Rect(825, 420, 70, 28),
    pygame.Rect(985, 350, 55, 28),
]

def rect_hits_map(rect):
    # The blocks are scenery only. Nothing on the map blocks the player.
    # The world wraps around, so there is no final edge to the playing space.
    return False


def wrap_position(rect):
    # Make the world feel endless: leaving one side brings you back
    # from the opposite side.
    if rect.right < 0:
        rect.left = WIDTH
    elif rect.left > WIDTH:
        rect.right = 0

    if rect.bottom < 285:
        rect.top = HEIGHT - 1
    elif rect.top > HEIGHT:
        rect.bottom = 285


def torus_delta(a, b, size):
    # Shortest distance between two points in a wrapping world.
    d = a - b
    if d > size / 2:
        d -= size
    elif d < -size / 2:
        d += size
    return d


def draw_map():
    # Tactical ground
    screen.fill((52, 58, 55))

    # Main roads
    pygame.draw.rect(screen, (72, 76, 72), (20, 395, WIDTH - 40, 105))
    pygame.draw.rect(screen, (72, 76, 72), (470, 285, 95, HEIGHT - 305))

    # Road markings
    for x in range(35, WIDTH - 35, 90):
        pygame.draw.rect(screen, (145, 140, 105), (x, 445, 45, 5))
    for y in range(300, HEIGHT - 30, 70):
        pygame.draw.rect(screen, (145, 140, 105), (515, y, 5, 35))

    # Building floors/areas
    for wall in MAP_WALLS:
        pygame.draw.rect(screen, (20, 23, 25), wall.inflate(8, 8), border_radius=3)
        pygame.draw.rect(screen, (95, 101, 105), wall, border_radius=2)
        pygame.draw.line(screen, (130, 135, 138), wall.topleft, wall.topright, 3)

    # Cover crates
    for cover in MAP_COVER:
        pygame.draw.rect(screen, (88, 67, 43), cover, border_radius=3)
        pygame.draw.rect(screen, (145, 108, 65), cover, 3, border_radius=3)
        pygame.draw.line(screen, (55, 43, 30), cover.topleft, cover.bottomright, 2)
        pygame.draw.line(screen, (55, 43, 30), cover.topright, cover.bottomleft, 2)

    # Map boundary
    pygame.draw.rect(screen, (18, 20, 21), (20, 285, WIDTH - 40, HEIGHT - 305), 5)

    # Spawn marker / objective
    pygame.draw.circle(screen, (45, 180, 210), (150, 400), 18, 2)
    marker = small_font.render("START", True, (80, 210, 230))
    screen.blit(marker, (120, 425))

    objective = small_font.render("ENDLESS TACTICAL GROUNDS", True, WHITE)
    screen.blit(objective, (WIDTH // 2 - objective.get_width() // 2, 292))


# ============================================================
# GAME VARIABLES
# ============================================================

level = 1

# Coins
coins = 0

# Experience
experience = 0

game_over = False
victory = False

level_message = ""
level_message_timer = 0

screen_shake = 0

# ============================================================
# RANDOM MISSION SYSTEM
# ============================================================
mission = ""
mission_target = 0
mission_progress = 0
mission_complete_timer = 0
enemies_defeated_this_level = 0
boss_objective_active = False
bombs = 3
bomb_cooldown = 0
bomb_explosions = []

def create_mission():
    global mission, mission_target, mission_progress, mission_complete_timer
    global boss_objective_active

    mission_progress = 0
    mission_complete_timer = 0
    boss_objective_active = False

    if level % 5 == 0:
        mission = "DEFEAT THE BOSS"
        mission_target = 1
        boss_objective_active = True
    else:
        mission = random.choice(["ELIMINATE ENEMIES", "ELIMINATE ALL ENEMIES"])
        if mission == "ELIMINATE ENEMIES":
            mission_target = min(len(enemies), random.randint(2, 4))
        else:
            mission_target = len(enemies)
        if mission_target < 1:
            mission_target = 1


def update_mission():
    global mission_progress, mission_complete_timer

    if mission_complete_timer > 0:
        return

    if mission == "DEFEAT THE BOSS":
        mission_progress = 1 if boss is None else 0
    else:
        mission_progress = min(mission_target, enemies_defeated_this_level)

    if mission_progress >= mission_target:
        mission_complete_timer = 180


def draw_mission():
    box = pygame.Rect(20, 125, 410, 82)
    pygame.draw.rect(screen, (15, 20, 24), box, border_radius=8)
    pygame.draw.rect(screen, CYAN, box, 2, border_radius=8)
    screen.blit(small_font.render("MISSION", True, CYAN), (35, 135))
    if mission == "DEFEAT THE BOSS":
        text = "Defeat the boss"
    else:
        text = f"{mission.title()}  {mission_progress}/{mission_target}"
    screen.blit(font.render(text, True, WHITE), (35, 163))

def draw_mission_completed():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(185)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))
    title = huge_font.render("MISSION COMPLETED!", True, YELLOW)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 250))
    text = font.render("Get ready! The next mission is coming...", True, WHITE)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 340))


# ============================================================
# WEAPONS / GUNS
# ============================================================

weapons = {
    "pistol": {
        "name": "Combat Pistol",
        "damage": 22,
        "range": 520,
        "cooldown": 240,
        "bullet_speed": 15,
        "pellets": 1,
        "spread": 0.02,
        "color": (205, 205, 215)
    },
    "smg": {
        "name": "Viper SMG",
        "damage": 14,
        "range": 500,
        "cooldown": 95,
        "bullet_speed": 17,
        "pellets": 1,
        "spread": 0.07,
        "color": (100, 115, 130)
    },
    "shotgun": {
        "name": "Thunder Shotgun",
        "damage": 16,
        "range": 360,
        "cooldown": 700,
        "bullet_speed": 13,
        "pellets": 7,
        "spread": 0.22,
        "color": (130, 85, 55)
    },
    "rifle": {
        "name": "Guardian Rifle",
        "damage": 30,
        "range": 650,
        "cooldown": 180,
        "bullet_speed": 19,
        "pellets": 1,
        "spread": 0.035,
        "color": (65, 70, 75)
    },
    "sniper": {
        "name": "Falcon Sniper",
        "damage": 75,
        "range": 900,
        "cooldown": 1050,
        "bullet_speed": 24,
        "pellets": 1,
        "spread": 0.008,
        "color": (55, 60, 70)
    }
}

current_weapon = "pistol"
attack_timer = 0
special_timer = 0
mouse_held = False
animation_timer = 0

# Projectiles / visual effects
bullets = []
muzzle_flashes = []

# ============================================================
# PLAYER
# ============================================================

player = pygame.Rect(150, 400, 50, 70)

player_max_health = 150
player_health = player_max_health

player_base_damage = 10
player_speed = 5
sprint_speed = 8.5

player_level = 1
player_angle = 0.0
boss_victory_timer = 0


# ============================================================
# ENEMY TYPES
# ============================================================

enemy_types = [

    {
        "name": "Goblin",
        "health": 60,
        "damage": 8,
        "speed": 1.5,
        "color": (170, 70, 70),
        "reward": 20
    },

    {
        "name": "Orc",
        "health": 100,
        "damage": 12,
        "speed": 1.2,
        "color": (70, 130, 70),
        "reward": 35
    },

    {
        "name": "Dark Knight",
        "health": 150,
        "damage": 18,
        "speed": 1.0,
        "color": (80, 80, 110),
        "reward": 50
    },

    {
        "name": "Demon",
        "health": 220,
        "damage": 25,
        "speed": 1.4,
        "color": (150, 50, 120),
        "reward": 75
    }
]


# ============================================================
# ENEMIES
# ============================================================

enemies = []


def create_enemy():

    enemy_data = random.choice(enemy_types)

    difficulty = 1 + (level - 1) * 0.18

    health = int(enemy_data["health"] * difficulty)
    damage = int(enemy_data["damage"] * difficulty)

    # Spawn inside the playable area. Blocks are passable.
    x = random.randint(500, WIDTH - 90)
    y = random.randint(310, HEIGHT - 110)
    test_rect = pygame.Rect(x, y, 50, 70)

    enemy = {
        "rect": test_rect,
        "name": enemy_data["name"],
        "health": health,
        "max_health": health,
        "damage": damage,
        "speed": enemy_data["speed"] + level * 0.03,
        "color": enemy_data["color"],
        "reward": int(enemy_data["reward"] * difficulty),
        "attack_timer": random.randint(0, 60),
        "hit_timer": 0,
        "animation": random.randint(0, 1000)
    }

    enemies.append(enemy)


# ============================================================
# BOSS
# ============================================================

boss = None


def create_boss():

    difficulty = 1 + (level - 1) * 0.25

    health = int(400 * difficulty)

    damage = int(20 * difficulty)

    return {

        "rect": pygame.Rect(780, 330, 90, 110),

        "name": "ELDER DEMON",

        "health": health,

        "max_health": health,

        "damage": damage,

        "speed": 1.0 + level * 0.02,

        "attack_timer": 0,

        "hit_timer": 0
    }


# ============================================================
# PARTICLES
# ============================================================

particles = []


def create_particles(x, y, color, amount=10):

    for _ in range(amount):

        particles.append({

            "x": x,

            "y": y,

            "dx": random.uniform(-3, 3),

            "dy": random.uniform(-3, 3),

            "life": random.randint(15, 35),

            "color": color
        })


def update_particles():

    for particle in particles[:]:

        particle["x"] += particle["dx"]

        particle["y"] += particle["dy"]

        particle["life"] -= 1

        if particle["life"] <= 0:

            particles.remove(particle)


def draw_particles():

    for particle in particles:

        pygame.draw.circle(

            screen,

            particle["color"],

            (int(particle["x"]), int(particle["y"])),

            4
        )


# ============================================================
# DAMAGE TEXT
# ============================================================

damage_texts = []


def create_damage_text(x, y, damage):

    damage_texts.append({

        "x": x,

        "y": y,

        "damage": damage,

        "life": 45
    })


def update_damage_texts():

    for text in damage_texts[:]:

        text["y"] -= 1

        text["life"] -= 1

        if text["life"] <= 0:

            damage_texts.remove(text)


def draw_damage_texts():

    for text in damage_texts:

        image = font.render(

            f"-{text['damage']}",

            True,

            YELLOW
        )

        screen.blit(

            image,

            (text["x"], text["y"])
        )


# ============================================================
# COIN TEXT
# ============================================================

coin_texts = []


def create_coin_text(x, y, amount):

    coin_texts.append({

        "x": x,

        "y": y,

        "amount": amount,

        "life": 60
    })


def update_coin_texts():

    for text in coin_texts[:]:

        text["y"] -= 1

        text["life"] -= 1

        if text["life"] <= 0:

            coin_texts.remove(text)


def draw_coin_texts():

    for text in coin_texts:

        image = font.render(

            f"+{text['amount']} COINS",

            True,

            YELLOW
        )

        screen.blit(

            image,

            (text["x"], text["y"])
        )


# ============================================================
# HEALTH BAR
# ============================================================

def draw_health_bar(
    x,
    y,
    width,
    height,
    health,
    max_health
):

    pygame.draw.rect(

        screen,

        RED,

        (x, y, width, height)
    )

    if health > 0:

        health_width = int(

            width * (health / max_health)
        )

        pygame.draw.rect(

            screen,

            GREEN,

            (x, y, health_width, height)
        )

    pygame.draw.rect(

        screen,

        BLACK,

        (x, y, width, height),

        2
    )


# ============================================================
# BACKGROUND
# ============================================================

def draw_background():
    draw_map()


# ============================================================
# HUMAN-LIKE PLAYER DRAWING
# ============================================================

def draw_limb(start_pos, end_pos, width, color):
    pygame.draw.line(screen, color, start_pos, end_pos, width)
    pygame.draw.circle(screen, color, (int(end_pos[0]), int(end_pos[1])), max(2, width // 2))


def draw_player():
    global animation_timer, player_angle

    mx, my = pygame.mouse.get_pos()
    player_angle = math.atan2(my - player.centery, mx - player.centerx)

    walk = math.sin(animation_timer * 0.18) * 3
    x = player.centerx
    y = player.centery

    # Ground shadow
    pygame.draw.ellipse(screen, (25, 25, 25), (x - 35, player.bottom - 2, 70, 18))

    # Body and legs
    pygame.draw.ellipse(screen, (42, 50, 58), (x - 20, y - 2, 40, 45))
    draw_limb((x - 10, y + 32), (x - 13 - walk, y + 62), 11, (35, 40, 48))
    draw_limb((x + 10, y + 32), (x + 13 + walk, y + 62), 11, (35, 40, 48))
    pygame.draw.ellipse(screen, BLACK, (x - 24 - walk, y + 56, 22, 10))
    pygame.draw.ellipse(screen, BLACK, (x + 2 + walk, y + 56, 22, 10))

    # Tactical vest
    pygame.draw.polygon(screen, (55, 68, 82), [(x-19,y-4),(x+19,y-4),(x+23,y+30),(x-23,y+30)])
    pygame.draw.rect(screen, (80, 92, 105), (x-10, y+2, 20, 26), border_radius=5)

    # Neck and head
    pygame.draw.rect(screen, SKIN, (x - 7, y - 19, 14, 14), border_radius=3)
    pygame.draw.ellipse(screen, SKIN, (x - 17, y - 45, 34, 34))
    pygame.draw.arc(screen, (35, 30, 25), (x-17,y-45,34,28), math.pi, math.pi*2, 6)
    pygame.draw.circle(screen, BLACK, (x - 6, y - 29), 2)
    pygame.draw.circle(screen, BLACK, (x + 6, y - 29), 2)

    # Arm aiming toward mouse
    aim_len = 33
    ax = x + math.cos(player_angle) * aim_len
    ay = y + math.sin(player_angle) * aim_len
    draw_limb((x + 13, y + 1), (ax, ay), 10, (55, 68, 82))
    draw_limb((x - 13, y + 4), (x - 6, y + 24), 10, (55, 68, 82))

    draw_gun()


# ============================================================
# GUN DRAWING
# ============================================================

def draw_gun():
    weapon = weapons[current_weapon]
    x = player.centerx
    y = player.centery + 2
    angle = player_angle
    length = {"pistol": 28, "smg": 34, "shotgun": 40, "rifle": 48, "sniper": 58}[current_weapon]
    width = {"pistol": 7, "smg": 8, "shotgun": 9, "rifle": 8, "sniper": 7}[current_weapon]

    hand_x = x + math.cos(angle) * 12
    hand_y = y + math.sin(angle) * 12
    end_x = hand_x + math.cos(angle) * length
    end_y = hand_y + math.sin(angle) * length

    pygame.draw.line(screen, (35, 35, 40), (hand_x, hand_y), (end_x, end_y), width)
    stock_x = hand_x - math.cos(angle) * 11
    stock_y = hand_y - math.sin(angle) * 11
    pygame.draw.line(screen, (70, 50, 35), (stock_x, stock_y), (hand_x, hand_y), max(4, width-2))

    # Sight / receiver
    pygame.draw.circle(screen, weapon["color"], (int(hand_x + math.cos(angle)*8), int(hand_y + math.sin(angle)*8)), 5)

    # Magazine for SMG/rifle
    if current_weapon in ("smg", "rifle"):
        px = hand_x + math.cos(angle + math.pi/2) * 8
        py = hand_y + math.sin(angle + math.pi/2) * 8
        pygame.draw.line(screen, (25,25,30), (int(px),int(py)), (int(px+math.cos(angle+math.pi/2)*9), int(py+math.sin(angle+math.pi/2)*9)), 5)

    # Sniper scope
    if current_weapon == "sniper":
        sx = hand_x + math.cos(angle) * 16
        sy = hand_y + math.sin(angle) * 16
        pygame.draw.line(screen, BLACK, (sx-7*math.sin(angle), sy+7*math.cos(angle)), (sx+7*math.sin(angle), sy-7*math.cos(angle)), 3)

    # Muzzle flash
    if muzzle_flashes:
        for flash in muzzle_flashes:
            if flash > 0:
                fx = end_x + math.cos(angle) * 8
                fy = end_y + math.sin(angle) * 8
                pygame.draw.polygon(screen, YELLOW, [
                    (fx, fy),
                    (fx + math.cos(angle+2.5)*15, fy + math.sin(angle+2.5)*15),
                    (fx + math.cos(angle)*22, fy + math.sin(angle)*22),
                    (fx + math.cos(angle-2.5)*15, fy + math.sin(angle-2.5)*15)
                ])
                break


# ============================================================
# ENEMY DRAWING
# ============================================================

def draw_enemy(enemy):
    rect = enemy["rect"]
    x = rect.centerx
    y = rect.centery
    enemy["angle"] = math.atan2(player.centery - y, player.centerx - x)
    walk = math.sin((animation_timer + enemy["animation"]) * 0.16) * 3

    pygame.draw.ellipse(screen, (25,25,25), (x-32, rect.bottom-2, 64, 16))
    pygame.draw.line(screen, (35,35,40), (x-10,y+25), (x-14-walk,y+57), 11)
    pygame.draw.line(screen, (35,35,40), (x+10,y+25), (x+14+walk,y+57), 11)

    pygame.draw.polygon(screen, enemy["color"], [(x-21,y-18),(x+21,y-18),(x+24,y+25),(x-24,y+25)])
    pygame.draw.rect(screen, (55,55,60), (x-10,y-8,20,25), border_radius=4)

    pygame.draw.rect(screen, DARK_SKIN, (x-7,y-34,14,12), border_radius=3)
    pygame.draw.ellipse(screen, enemy["color"], (x-17,y-62,34,34))

    pygame.draw.circle(screen, RED, (x-6,y-45), 2)
    pygame.draw.circle(screen, RED, (x+6,y-45), 2)

    pygame.draw.line(screen, enemy["color"], (x+15,y-9), (x+28,y+10), 10)
    pygame.draw.line(screen, enemy["color"], (x-15,y-7), (x-25,y+12), 10)

    # Enemy melee weapon remains visible while the player uses guns.
    pygame.draw.line(screen, STEEL, (x+25,y+10), (x+48,y-10), 6)

    draw_health_bar(rect.x, rect.y-40, rect.width, 10, enemy["health"], enemy["max_health"])

    name_image = small_font.render(enemy["name"], True, WHITE)
    screen.blit(name_image, (rect.x, rect.y-65))


# ============================================================
# BOSS DRAWING
# ============================================================

def draw_boss():

    if boss is None:

        return

    rect = boss["rect"]

    # Shadow
    pygame.draw.ellipse(

        screen,

        BLACK,

        (rect.x - 10, rect.bottom - 5, 110, 25)
    )

    # Body
    pygame.draw.rect(

        screen,

        PURPLE,

        rect
    )

    # Head
    pygame.draw.circle(

        screen,

        (120, 50, 130),

        (rect.centerx, rect.y - 25),

        35
    )

    # Eyes
    pygame.draw.circle(

        screen,

        YELLOW,

        (rect.centerx - 12, rect.y - 30),

        7
    )

    pygame.draw.circle(

        screen,

        YELLOW,

        (rect.centerx + 12, rect.y - 30),

        7
    )

    # Boss weapon
    pygame.draw.line(

        screen,

        ORANGE,

        (rect.right, rect.centery),

        (rect.right + 55, rect.centery - 45),

        12
    )

    # Health
    draw_health_bar(

        rect.x - 10,

        rect.y - 70,

        110,

        15,

        boss["health"],

        boss["max_health"]
    )

    name_image = font.render(

        boss["name"],

        True,

        YELLOW
    )

    screen.blit(

        name_image,

        (rect.x - 10, rect.y - 100)
    )


# ============================================================
# SPAWN ENEMIES
# ============================================================

def spawn_level_enemies():

    enemies.clear()

    # More enemies every level
    # No final level: every new level can create more enemies.
    number_of_enemies = 3 + level // 2

    for _ in range(number_of_enemies):

        create_enemy()


# ============================================================
# NEXT LEVEL
# ============================================================

def start_next_level():

    global level
    global boss
    global player_health
    global player_max_health
    global player_level
    global level_message
    global level_message_timer
    global coins
    global enemies_defeated_this_level, mission_complete_timer

    # Move to next level
    level += 1
    enemies_defeated_this_level = 0
    mission_complete_timer = 0

    # ========================================================
    # INCREASE PLAYER LIFE EVERY LEVEL
    # ========================================================

    player_max_health += 10

    # Fully restore player's life
    player_health = player_max_health

    # ========================================================
    # PLAYER LEVEL UP EVERY 3 LEVELS
    # ========================================================

    if level % 3 == 0:

        player_level += 1

        player_max_health += 20

        # Full heal again after player level-up
        player_health = player_max_health

    # ========================================================
    # LEVEL COMPLETION COIN REWARD
    # ========================================================

    level_coin_reward = 25 + (level * 5)

    coins += level_coin_reward

    create_coin_text(

        player.centerx,

        player.y - 100,

        level_coin_reward
    )

    # ========================================================
    # BOSS EVERY 5 LEVELS
    # ========================================================

    if level % 5 == 0:

        enemies.clear()

        boss = create_boss()

        level_message = f"BOSS LEVEL {level}!"

    else:

        boss = None

        spawn_level_enemies()

        level_message = f"LEVEL {level}"

    level_message_timer = 180
    create_mission()


# ============================================================
# BOMB SYSTEM
# ============================================================

def use_bomb():
    global bombs, bomb_cooldown

    if game_over or mission_complete_timer > 0:
        return
    if bombs <= 0 or bomb_cooldown > 0:
        return

    mx, my = pygame.mouse.get_pos()
    dx = mx - player.centerx
    dy = my - player.centery
    distance = math.hypot(dx, dy)

    if distance == 0:
        dx, dy = 1, 0
        distance = 1

    throw_distance = min(320, distance)

    bombs -= 1
    bomb_cooldown = 45

    bomb_explosions.append({
        "x": player.centerx + dx / distance * throw_distance,
        "y": player.centery + dy / distance * throw_distance,
        "timer": 18,
        "radius": 120
    })


def update_bombs():
    global bombs, bomb_cooldown
    global enemies_defeated_this_level, coins, experience
    global boss, boss_victory_timer

    if bomb_cooldown > 0:
        bomb_cooldown -= 1

    for explosion in bomb_explosions[:]:
        explosion["timer"] -= 1

        if explosion["timer"] > 0:
            continue

        ex = explosion["x"]
        ey = explosion["y"]
        radius = explosion["radius"]

        for enemy in enemies[:]:
            distance = math.hypot(
                enemy["rect"].centerx - ex,
                enemy["rect"].centery - ey
            )

            if distance <= radius:
                damage = 85 + player_level * 5
                enemy["health"] -= damage
                enemy["hit_timer"] = 10

                create_damage_text(
                    enemy["rect"].x,
                    enemy["rect"].y - 80,
                    damage
                )
                create_particles(
                    enemy["rect"].centerx,
                    enemy["rect"].centery,
                    ORANGE,
                    15
                )

                if enemy["health"] <= 0:
                    enemies_defeated_this_level += 1
                    reward = enemy["reward"]
                    coins += reward
                    experience += reward * 2
                    create_coin_text(
                        enemy["rect"].x,
                        enemy["rect"].y - 100,
                        reward
                    )
                    create_particles(
                        enemy["rect"].centerx,
                        enemy["rect"].centery,
                        RED,
                        20
                    )
                    enemies.remove(enemy)

        if boss is not None:
            distance = math.hypot(
                boss["rect"].centerx - ex,
                boss["rect"].centery - ey
            )

            if distance <= radius:
                damage = 100 + player_level * 8
                boss["health"] -= damage
                boss["hit_timer"] = 10

                create_damage_text(
                    boss["rect"].x,
                    boss["rect"].y - 120,
                    damage
                )
                create_particles(
                    boss["rect"].centerx,
                    boss["rect"].centery,
                    YELLOW,
                    20
                )

                if boss["health"] <= 0:
                    reward = 250 + level * 10
                    coins += reward
                    experience += 500 + level * 20
                    create_coin_text(
                        boss["rect"].x,
                        boss["rect"].y - 150,
                        reward
                    )
                    create_particles(
                        boss["rect"].centerx,
                        boss["rect"].centery,
                        YELLOW,
                        45
                    )
                    boss = None
                    boss_victory_timer = 0

        bomb_explosions.remove(explosion)


def draw_bombs():
    for explosion in bomb_explosions:
        progress = 1 - (explosion["timer"] / 18)
        radius = max(10, int(explosion["radius"] * progress))

        pygame.draw.circle(
            screen,
            ORANGE,
            (int(explosion["x"]), int(explosion["y"])),
            radius,
            6
        )

        pygame.draw.circle(
            screen,
            YELLOW,
            (int(explosion["x"]), int(explosion["y"])),
            max(5, radius // 2),
            3
        )

    status = "READY" if bomb_cooldown == 0 else "RECHARGING"
    text = small_font.render(
        f"BOMBS: {bombs}  [B] {status}",
        True,
        ORANGE
    )
    screen.blit(text, (25, 112))


# ============================================================
# BOSS GPS / MAP GUIDANCE
# ============================================================

def draw_boss_guide():
    if mission != "DEFEAT THE BOSS" or boss is None:
        return

    dx = torus_delta(
        boss["rect"].centerx,
        player.centerx,
        WIDTH
    )
    dy = torus_delta(
        boss["rect"].centery,
        player.centery,
        HEIGHT - 285
    )

    distance = math.hypot(dx, dy)

    if distance < 1:
        direction = "BOSS IS HERE!"
    else:
        angle = math.degrees(math.atan2(-dy, dx))

        if -22.5 <= angle < 22.5:
            direction = "RIGHT"
        elif 22.5 <= angle < 67.5:
            direction = "UP-RIGHT"
        elif 67.5 <= angle < 112.5:
            direction = "UP"
        elif 112.5 <= angle < 157.5:
            direction = "UP-LEFT"
        elif angle >= 157.5 or angle < -157.5:
            direction = "LEFT"
        elif -157.5 <= angle < -112.5:
            direction = "DOWN-LEFT"
        elif -112.5 <= angle < -67.5:
            direction = "DOWN"
        else:
            direction = "DOWN-RIGHT"

        direction = f"{direction}  {int(distance)}m"

    box = pygame.Rect(WIDTH // 2 - 210, 112, 420, 45)

    pygame.draw.rect(
        screen,
        (25, 18, 12),
        box,
        border_radius=8
    )
    pygame.draw.rect(
        screen,
        ORANGE,
        box,
        2,
        border_radius=8
    )

    guide_text = font.render(
        "TARGET BOSS  →  " + direction,
        True,
        ORANGE
    )

    screen.blit(
        guide_text,
        (
            box.centerx - guide_text.get_width() // 2,
            box.y + 10
        )
    )


# ============================================================
# PLAYER GUN ATTACK
# ============================================================

def spawn_bullet():
    global attack_timer

    weapon = weapons[current_weapon]
    if attack_timer > 0:
        return

    attack_timer = weapon["cooldown"]

    base_angle = player_angle
    muzzle_x = player.centerx + math.cos(base_angle) * 40
    muzzle_y = player.centery + math.sin(base_angle) * 40

    for _ in range(weapon["pellets"]):
        angle = base_angle + random.uniform(-weapon["spread"], weapon["spread"])
        bullets.append({
            "x": muzzle_x,
            "y": muzzle_y,
            "dx": math.cos(angle) * weapon["bullet_speed"],
            "dy": math.sin(angle) * weapon["bullet_speed"],
            "damage": weapon["damage"] + player_level * 2,
            "life": int(weapon["range"] / weapon["bullet_speed"]),
            "radius": 4
        })

    muzzle_flashes[:] = [3]
    create_particles(muzzle_x, muzzle_y, YELLOW, 4)


def update_bullets():
    global coins, experience, boss, boss_victory_timer
    global enemies_defeated_this_level, mission_progress, mission_complete_timer

    for bullet in bullets[:]:
        bullet["x"] += bullet["dx"]
        bullet["y"] += bullet["dy"]
        bullet["life"] -= 1

        # Bullets also wrap around the endless world.
        if bullet["x"] < 0:
            bullet["x"] = WIDTH
        elif bullet["x"] > WIDTH:
            bullet["x"] = 0

        if bullet["y"] < 285:
            bullet["y"] = HEIGHT - 1
        elif bullet["y"] > HEIGHT:
            bullet["y"] = 285

        if bullet["life"] <= 0:
            bullets.remove(bullet)
            continue

        hit = False
        point = (int(bullet["x"]), int(bullet["y"]))

        for enemy in enemies[:]:
            if enemy["rect"].inflate(10, 10).collidepoint(point):
                enemy["health"] -= bullet["damage"]
                enemy["hit_timer"] = 8
                create_damage_text(enemy["rect"].x, enemy["rect"].y-80, bullet["damage"])
                create_particles(enemy["rect"].centerx, enemy["rect"].centery, YELLOW, 7)
                if enemy["health"] <= 0:
                    enemies_defeated_this_level += 1
                    reward = enemy["reward"]
                    coins += reward
                    experience += reward * 2
                    create_coin_text(enemy["rect"].x, enemy["rect"].y-100, reward)
                    create_particles(enemy["rect"].centerx, enemy["rect"].centery, RED, 18)
                    enemies.remove(enemy)
                hit = True
                break

        if not hit and boss is not None and boss["rect"].inflate(12, 12).collidepoint(point):
            boss["health"] -= bullet["damage"]
            boss["hit_timer"] = 8
            create_damage_text(boss["rect"].x, boss["rect"].y-120, bullet["damage"])
            create_particles(boss["rect"].centerx, boss["rect"].centery, PURPLE, 8)
            if boss["health"] <= 0:
                reward = 250 + level * 10
                coins += reward
                experience += 500 + level * 20
                create_coin_text(boss["rect"].x, boss["rect"].y-150, reward)
                create_particles(boss["rect"].centerx, boss["rect"].centery, YELLOW, 45)
                boss = None
                mission_progress = 1
                mission_complete_timer = 150
                boss_victory_timer = 0
            hit = True

        if hit and bullet in bullets:
            bullets.remove(bullet)


def draw_bullets():
    for bullet in bullets:
        pygame.draw.circle(screen, YELLOW, (int(bullet["x"]), int(bullet["y"])), bullet["radius"])


# Keep the old function name so the game's controls stay easy to follow.
def player_attack():
    spawn_bullet()


# ============================================================
# SPECIAL ATTACK
# ============================================================

def special_attack():

    global special_timer
    global coins
    global experience
    global screen_shake
    global boss
    global boss_victory_timer
    global enemies_defeated_this_level

    if special_timer > 0:

        return

    special_timer = 180

    radius = 150

    damage = 60 + player_level * 8

    create_particles(

        player.centerx,

        player.centery,

        CYAN,

        60
    )

    screen_shake = 12

    # ========================================================
    # DAMAGE ENEMIES
    # ========================================================

    for enemy in enemies[:]:

        distance = math.hypot(

            player.centerx - enemy["rect"].centerx,

            player.centery - enemy["rect"].centery
        )

        if distance <= radius:

            enemy["health"] -= damage

            create_damage_text(

                enemy["rect"].x,

                enemy["rect"].y - 80,

                damage
            )

            if enemy["health"] <= 0:

                enemies_defeated_this_level += 1
                coin_reward = enemy["reward"]

                coins += coin_reward

                experience += enemy["reward"] * 2

                create_coin_text(

                    enemy["rect"].x,

                    enemy["rect"].y - 100,

                    coin_reward
                )

                enemies.remove(enemy)

    # ========================================================
    # DAMAGE BOSS
    # ========================================================

    if boss is not None:

        distance = math.hypot(

            player.centerx - boss["rect"].centerx,

            player.centery - boss["rect"].centery
        )

        if distance <= radius + 60:

            boss["health"] -= damage

            create_damage_text(

                boss["rect"].x,

                boss["rect"].y - 120,

                damage
            )

            if boss["health"] <= 0:

                boss_coin_reward = 300

                coins += boss_coin_reward

                experience += 500
                boss_victory_timer = 0

                create_coin_text(

                    boss["rect"].x,

                    boss["rect"].y - 150,

                    boss_coin_reward
                )

                boss = None
                mission_progress = 1
                mission_complete_timer = 150


# ============================================================
# ENEMY MOVEMENT AND ATTACK
# ============================================================

def update_enemies():

    global player_health
    global game_over
    global screen_shake

    for enemy in enemies:

        rect = enemy["rect"]

        dx = torus_delta(player.centerx, rect.centerx, WIDTH)
        dy = torus_delta(player.centery, rect.centery, HEIGHT - 285)

        distance = math.hypot(dx, dy)

        # Enemies continuously chase the player.
        if distance > 55 and distance != 0:
            move_x = int(dx / distance * enemy["speed"])
            move_y = int(dy / distance * enemy["speed"])
            rect.x += move_x
            rect.y += move_y
            wrap_position(rect)

        # Attack player
        if distance <= 65:

            enemy["attack_timer"] -= 1

            if enemy["attack_timer"] <= 0:

                damage = enemy["damage"]

                player_health -= damage

                create_damage_text(

                    player.x,

                    player.y - 30,

                    damage
                )

                create_particles(

                    player.centerx,

                    player.centery,

                    RED,

                    10
                )

                screen_shake = 6

                enemy["attack_timer"] = 70

                if player_health <= 0:

                    player_health = 0

                    game_over = True


# ============================================================
# BOSS MOVEMENT
# ============================================================

def update_boss():

    global player_health
    global game_over
    global screen_shake

    if boss is None:

        return

    rect = boss["rect"]

    dx = player.centerx - rect.centerx

    dy = player.centery - rect.centery

    distance = math.hypot(dx, dy)

    if distance > 90:

        if distance != 0:

            rect.x += int(

                dx / distance * boss["speed"]
            )

            rect.y += int(

                dy / distance * boss["speed"]
            )

    else:

        boss["attack_timer"] -= 1

        if boss["attack_timer"] <= 0:

            damage = boss["damage"]

            player_health -= damage

            create_damage_text(

                player.x,

                player.y - 40,

                damage
            )

            create_particles(

                player.centerx,

                player.centery,

                PURPLE,

                20
            )

            screen_shake = 10

            boss["attack_timer"] = 60

            if player_health <= 0:

                player_health = 0

                game_over = True


# ============================================================
# PLAYER MOVEMENT
# ============================================================

def move_player():
    if game_over:
        return

    keys = pygame.key.get_pressed()

    # Hold SHIFT to run faster.
    running = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
    speed = sprint_speed if running else player_speed

    dx = 0
    dy = 0

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        dx -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        dx += speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        dy -= speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        dy += speed

    if dx != 0 and dy != 0:
        dx *= 0.707
        dy *= 0.707

    # Buildings do not block you. The world wraps around forever.
    player.x += int(dx)
    player.y += int(dy)
    wrap_position(player)


# ============================================================
# LEVEL PROGRESSION
# ============================================================

def check_level_complete():
    update_mission()


# ============================================================
# USER INTERFACE
# ============================================================

def draw_minimap():
    # Small tactical minimap in the top-right corner.
    map_w = 210
    map_h = 130
    map_x = WIDTH - map_w - 20
    map_y = 20

    pygame.draw.rect(screen, (18, 22, 24), (map_x, map_y, map_w, map_h), border_radius=6)
    pygame.draw.rect(screen, (120, 130, 135), (map_x, map_y, map_w, map_h), 2, border_radius=6)

    scale_x = map_w / WIDTH
    scale_y = map_h / HEIGHT

    for wall in MAP_WALLS:
        r = pygame.Rect(
            map_x + int(wall.x * scale_x),
            map_y + int(wall.y * scale_y),
            max(2, int(wall.width * scale_x)),
            max(2, int(wall.height * scale_y))
        )
        pygame.draw.rect(screen, (110, 115, 118), r)

    pygame.draw.circle(
        screen, CYAN,
        (map_x + int(player.centerx * scale_x), map_y + int(player.centery * scale_y)),
        4
    )

    for enemy in enemies:
        pygame.draw.circle(
            screen, RED,
            (map_x + int(enemy["rect"].centerx * scale_x), map_y + int(enemy["rect"].centery * scale_y)),
            3
        )

    if boss is not None:
        pygame.draw.circle(
            screen, YELLOW,
            (map_x + int(boss["rect"].centerx * scale_x), map_y + int(boss["rect"].centery * scale_y)),
            5
        )

    title = small_font.render("MAP", True, WHITE)
    screen.blit(title, (map_x + 8, map_y + 6))


def draw_ui():

    # ========================================================
    # PLAYER HEALTH
    # ========================================================

    draw_health_bar(

        25,

        25,

        280,

        25,

        player_health,

        player_max_health
    )

    hp_text = small_font.render(

        f"HP {player_health}/{player_max_health}",

        True,

        WHITE
    )

    screen.blit(

        hp_text,

        (30, 52)
    )

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
        sprint_text = small_font.render("RUNNING - SHIFT", True, CYAN)
        screen.blit(sprint_text, (30, 78))

    # ========================================================
    # PLAYER LEVEL
    # ========================================================

    level_text = font.render(

        f"Player Level: {player_level}",

        True,

        YELLOW
    )

    screen.blit(

        level_text,

        (330, 25)
    )

    # ========================================================
    # WORLD LEVEL
    # ========================================================

    world_text = font.render(

        f"World Level: {level}",

        True,

        CYAN
    )

    screen.blit(

        world_text,

        (330, 55)
    )

    # ========================================================
    # COINS AND XP
    # ========================================================

    coin_image = small_font.render(

        f"Coins: {coins}",

        True,

        YELLOW
    )

    screen.blit(

        coin_image,

        (25, 90)
    )

    xp_image = small_font.render(

        f"XP: {experience}",

        True,

        WHITE
    )

    screen.blit(

        xp_image,

        (150, 90)
    )

    # ========================================================
    # WEAPON
    # ========================================================

    weapon_text = font.render(

        f"Weapon: {weapons[current_weapon]['name']}",

        True,

        weapons[current_weapon]["color"]
    )

    screen.blit(

        weapon_text,

        (700, 25)
    )

    # ========================================================
    # CONTROLS
    # ========================================================

    controls = small_font.render(

        "WASD / Arrows = Move | Mouse = Aim/Shoot | E = Special",

        True,

        WHITE
    )

    screen.blit(

        controls,

        (280, HEIGHT - 35)
    )

    # ========================================================
    # WEAPON CONTROLS
    # ========================================================

    weapon_controls = small_font.render(

        "1 Pistol  2 SMG  3 Shotgun  4 Rifle  5 Sniper",

        True,

        WHITE
    )

    screen.blit(

        weapon_controls,

        (25, HEIGHT - 35)
    )


# ============================================================
# AIM / CROSSHAIR
# ============================================================

def draw_crosshair():
    if game_over or boss_victory_timer > 0:
        return
    mx, my = pygame.mouse.get_pos()
    pygame.draw.circle(screen, WHITE, (mx, my), 10, 1)
    pygame.draw.line(screen, WHITE, (mx - 16, my), (mx - 6, my), 2)
    pygame.draw.line(screen, WHITE, (mx + 6, my), (mx + 16, my), 2)
    pygame.draw.line(screen, WHITE, (mx, my - 16), (mx, my - 6), 2)
    pygame.draw.line(screen, WHITE, (mx, my + 6), (mx, my + 16), 2)


# ============================================================
# LEVEL MESSAGE
# ============================================================

def draw_level_message():

    if level_message_timer <= 0:

        return

    text = huge_font.render(

        level_message,

        True,

        YELLOW
    )

    screen.blit(

        text,

        (
            WIDTH // 2 - text.get_width() // 2,

            180
        )
    )


# ============================================================
# BOSS VICTORY SCREEN
# ============================================================

def draw_victory():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(205)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    title = huge_font.render("CONGRATULATIONS!", True, YELLOW)
    screen.blit(title, (WIDTH//2-title.get_width()//2, 180))

    text = big_font.render("BOSS DEFEATED!", True, WHITE)
    screen.blit(text, (WIDTH//2-text.get_width()//2, 285))

    reward = font.render(f"Coins: {coins}    XP: {experience}", True, CYAN)
    screen.blit(reward, (WIDTH//2-reward.get_width()//2, 355))

    next_text = font.render("Get ready for the next level...", True, WHITE)
    screen.blit(next_text, (WIDTH//2-next_text.get_width()//2, 415))


# ============================================================
# GAME OVER SCREEN
# ============================================================

play_again_button = pygame.Rect(WIDTH // 2 - 140, 390, 280, 60)
exit_button = pygame.Rect(WIDTH // 2 - 140, 470, 280, 60)

def draw_menu_button(rect, text):
    mouse_pos = pygame.mouse.get_pos()
    hovered = rect.collidepoint(mouse_pos)
    fill = (80, 125, 190) if hovered else (45, 75, 115)
    pygame.draw.rect(screen, fill, rect, border_radius=12)
    pygame.draw.rect(screen, WHITE, rect, 2, border_radius=12)
    image = font.render(text, True, WHITE)
    screen.blit(image, (rect.centerx - image.get_width() // 2, rect.centery - image.get_height() // 2))


def draw_game_over():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(205)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    text = huge_font.render("YOU WERE DEFEATED", True, RED)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 170))

    coins_result = font.render(f"Coins collected: {coins}", True, YELLOW)
    screen.blit(coins_result, (WIDTH // 2 - coins_result.get_width() // 2, 285))

    level_result = font.render(f"World Level Reached: {level}", True, CYAN)
    screen.blit(level_result, (WIDTH // 2 - level_result.get_width() // 2, 320))

    draw_menu_button(play_again_button, "PLAY AGAIN")
    draw_menu_button(exit_button, "EXIT GAME")


# ============================================================
# RESTART GAME
# ============================================================

def restart_game():
    global level, coins, experience
    global player_level, player_max_health, player_health
    global current_weapon, attack_timer, special_timer
    global game_over, victory, boss, boss_victory_timer
    global attack_animation, mouse_held, player_angle
    global animation_timer
    global enemies_defeated_this_level, mission_complete_timer

    level = 1
    coins = 0
    experience = 0
    player_level = 1
    player_max_health = 150
    player_health = 150
    current_weapon = "pistol"
    attack_timer = 0
    special_timer = 0
    attack_animation = 0
    player_angle = 0.0
    mouse_held = False
    bombs = 3
    bomb_cooldown = 0
    bomb_explosions.clear()
    animation_timer = 0
    enemies_defeated_this_level = 0
    mission_complete_timer = 0
    game_over = False
    victory = False
    boss = None
    boss_victory_timer = 0
    player.x = 150
    player.y = 400
    enemies.clear()
    bullets.clear()
    particles.clear()
    damage_texts.clear()
    coin_texts.clear()
    muzzle_flashes.clear()
    spawn_level_enemies()
    create_mission()



# ============================================================
# ULTIMATE GAMEPLAY UPGRADE LAYER
# ============================================================
# These upgrades keep the original game style and controls, while adding:
# - guided missions and objective markers
# - stamina sprinting
# - armor
# - weapon upgrades bought with coins
# - supply crates / pickups
# - smarter enemy movement and separation
# - multi-phase boss fights
# - improved minimap/objective display
# - pause system
# - endless level progression

paused = False

# Player protection / stamina
armor_max = 100
armor = armor_max
stamina_max = 100.0
stamina = stamina_max
is_sprinting = False

# Weapon upgrades
weapon_levels = {name: 1 for name in weapons}
weapon_upgrade_cost = {name: 100 for name in weapons}

# Mission supplies
mission_crates = []
mission_crates_collected = 0

# World pickups
pickups = []

# Small notification system
notifications = []


def notify(text, color=WHITE, life=150):
    notifications.append({"text": text, "color": color, "life": life})


def update_notifications():
    for item in notifications[:]:
        item["life"] -= 1
        if item["life"] <= 0:
            notifications.remove(item)


def draw_notifications():
    y = 215
    for item in notifications[-3:]:
        image = small_font.render(item["text"], True, item["color"])
        screen.blit(image, (WIDTH // 2 - image.get_width() // 2, y))
        y += 25


def damage_player(amount):
    global armor, player_health, game_over, screen_shake

    # Armor absorbs part of incoming damage first.
    absorbed = min(armor, int(amount * 0.60))
    armor -= absorbed
    health_damage = max(1, amount - absorbed)
    player_health -= health_damage

    create_damage_text(player.centerx, player.y - 35, health_damage)
    create_particles(player.centerx, player.centery, RED, 10)
    screen_shake = max(screen_shake, 6)

    if player_health <= 0:
        player_health = 0
        game_over = True


def spawn_pickups():
    # A few useful pickups appear on each normal level.
    pickups.clear()
    for _ in range(min(2 + level // 6, 6)):
        x = random.randint(80, WIDTH - 80)
        y = random.randint(315, HEIGHT - 45)
        kind = random.choice(["health", "armor", "ammo", "bomb"])
        pickups.append({"rect": pygame.Rect(x, y, 26, 26), "kind": kind, "pulse": random.randint(0, 100)})


def update_pickups():
    global player_health, armor, bombs

    for item in pickups[:]:
        item["pulse"] += 1
        if player.colliderect(item["rect"]):
            kind = item["kind"]
            if kind == "health":
                old = player_health
                player_health = min(player_max_health, player_health + 35)
                notify(f"MED KIT +{player_health - old} HP", GREEN)
            elif kind == "armor":
                old = armor
                armor = min(armor_max, armor + 35)
                notify(f"ARMOR +{armor - old}", CYAN)
            elif kind == "ammo":
                for weapon_name in reserve_ammo:
                    reserve_ammo[weapon_name] += 15
                notify("AMMO SUPPLY +15 EACH", YELLOW)
            elif kind == "bomb":
                bombs = min(6, bombs + 1)
                notify("BOMB +1", ORANGE)
            pickups.remove(item)


def draw_pickups():
    labels = {"health": (GREEN, "+") , "armor": (CYAN, "A"), "ammo": (YELLOW, "M"), "bomb": (ORANGE, "B")}
    for item in pickups:
        rect = item["rect"]
        color, label = labels[item["kind"]]
        pulse = int(math.sin(item["pulse"] * 0.12) * 3)
        pygame.draw.circle(screen, color, rect.center, 15 + pulse, 2)
        image = font.render(label, True, color)
        screen.blit(image, (rect.centerx - image.get_width() // 2, rect.centery - image.get_height() // 2))


def create_guided_mission():
    global mission, mission_target, mission_progress, mission_complete_timer
    global boss_objective_active, mission_crates, mission_crates_collected

    mission_progress = 0
    mission_complete_timer = 0
    boss_objective_active = False
    mission_crates.clear()
    mission_crates_collected = 0

    if level % 5 == 0:
        mission = "DEFEAT THE BOSS"
        mission_target = 1
        boss_objective_active = True
        return

    mission = random.choice([
        "ELIMINATE ENEMIES",
        "ELIMINATE ALL ENEMIES",
        "COLLECT SUPPLIES"
    ])

    if mission == "ELIMINATE ENEMIES":
        mission_target = min(len(enemies), random.randint(3, 5))
        mission_target = max(1, mission_target)
    elif mission == "ELIMINATE ALL ENEMIES":
        mission_target = max(1, len(enemies))
    else:
        mission_target = 3
        for _ in range(mission_target):
            mission_crates.append({
                "rect": pygame.Rect(random.randint(100, WIDTH - 100), random.randint(320, HEIGHT - 60), 30, 30),
                "pulse": random.randint(0, 100)
            })


def update_guided_mission():
    global mission_progress, mission_complete_timer

    if mission_complete_timer > 0:
        return

    if mission == "DEFEAT THE BOSS":
        mission_progress = 1 if boss is None else 0
    elif mission == "COLLECT SUPPLIES":
        mission_progress = mission_crates_collected
    else:
        mission_progress = min(mission_target, enemies_defeated_this_level)

    if mission_progress >= mission_target:
        mission_complete_timer = 180
        notify("MISSION COMPLETE!", YELLOW, 180)


def draw_mission_crates():
    for crate in mission_crates:
        crate["pulse"] += 1
        r = crate["rect"]
        pulse = int(math.sin(crate["pulse"] * 0.12) * 3)
        pygame.draw.rect(screen, YELLOW, r.inflate(pulse, pulse), 3, border_radius=4)
        image = small_font.render("SUPPLY", True, YELLOW)
        screen.blit(image, (r.x - 8, r.y - 22))


def update_mission_crates():
    global mission_crates_collected, coins
    if mission != "COLLECT SUPPLIES" or mission_complete_timer > 0:
        return
    for crate in mission_crates[:]:
        if player.colliderect(crate["rect"]):
            mission_crates.remove(crate)
            mission_crates_collected += 1
            coins += 15
            notify("SUPPLY COLLECTED", YELLOW)


def direction_name(dx, dy):
    if abs(dx) < 25 and abs(dy) < 25:
        return "OBJECTIVE HERE"
    angle = math.degrees(math.atan2(-dy, dx))
    if -22.5 <= angle < 22.5: return "RIGHT"
    if 22.5 <= angle < 67.5: return "UP-RIGHT"
    if 67.5 <= angle < 112.5: return "UP"
    if 112.5 <= angle < 157.5: return "UP-LEFT"
    if angle >= 157.5 or angle < -157.5: return "LEFT"
    if -157.5 <= angle < -112.5: return "DOWN-LEFT"
    if -112.5 <= angle < -67.5: return "DOWN"
    return "DOWN-RIGHT"


def get_objective_position():
    if mission == "DEFEAT THE BOSS" and boss is not None:
        return boss["rect"].center
    if mission == "COLLECT SUPPLIES" and mission_crates:
        # Nearest supply crate.
        nearest = min(mission_crates, key=lambda c: math.hypot(c["rect"].centerx - player.centerx, c["rect"].centery - player.centery))
        return nearest["rect"].center
    if enemies:
        nearest = min(enemies, key=lambda e: math.hypot(e["rect"].centerx - player.centerx, e["rect"].centery - player.centery))
        return nearest["rect"].center
    return None


def draw_objective_guide():
    target = get_objective_position()
    if target is None or mission_complete_timer > 0:
        return

    dx = torus_delta(target[0], player.centerx, WIDTH)
    dy = torus_delta(target[1], player.centery, HEIGHT - 285)
    distance = math.hypot(dx, dy)
    direction = direction_name(dx, dy)

    label = "BOSS" if mission == "DEFEAT THE BOSS" else "OBJECTIVE"
    box = pygame.Rect(WIDTH // 2 - 220, 112, 440, 45)
    pygame.draw.rect(screen, (20, 18, 12), box, border_radius=8)
    pygame.draw.rect(screen, ORANGE if mission == "DEFEAT THE BOSS" else CYAN, box, 2, border_radius=8)
    image = font.render(f"{label}  →  {direction}  {int(distance)}m", True, ORANGE if mission == "DEFEAT THE BOSS" else CYAN)
    screen.blit(image, (box.centerx - image.get_width() // 2, box.y + 10))

    # Edge arrow when the objective is far away.
    if distance > 220:
        center = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
        angle = math.atan2(dy, dx)
        ax = center.x + math.cos(angle) * 170
        ay = center.y + math.sin(angle) * 170
        size = 18
        points = [
            (ax + math.cos(angle) * size, ay + math.sin(angle) * size),
            (ax + math.cos(angle + 2.5) * size, ay + math.sin(angle + 2.5) * size),
            (ax + math.cos(angle - 2.5) * size, ay + math.sin(angle - 2.5) * size),
        ]
        pygame.draw.polygon(screen, ORANGE if mission == "DEFEAT THE BOSS" else CYAN, points)


def buy_weapon_upgrade():
    global coins
    cost = weapon_upgrade_cost[current_weapon]
    level_now = weapon_levels[current_weapon]
    if level_now >= 5:
        notify("WEAPON MAX LEVEL", YELLOW)
        return
    if coins < cost:
        notify(f"NEED {cost} COINS TO UPGRADE", RED)
        return
    coins -= cost
    weapon_levels[current_weapon] += 1
    weapon_upgrade_cost[current_weapon] = int(cost * 1.6)
    notify(f"{weapons[current_weapon]['name']} UPGRADED TO LV {weapon_levels[current_weapon]}", GREEN, 180)


def upgraded_weapon_damage():
    return weapons[current_weapon]["damage"] + player_level * 2 + player_base_damage + (weapon_levels[current_weapon] - 1) * 9


def spawn_bullet_upgraded():
    global attack_timer

    weapon = weapons[current_weapon]
    if attack_timer > 0:
        return

    attack_timer = weapon["cooldown"]
    mx, my = pygame.mouse.get_pos()
    base_angle = math.atan2(my - player.centery, mx - player.centerx)
    muzzle_x = player.centerx + math.cos(base_angle) * 30
    muzzle_y = player.centery + math.sin(base_angle) * 30

    for _ in range(weapon["pellets"]):
        angle = base_angle + random.uniform(-weapon["spread"], weapon["spread"])
        bullets.append({
            "x": muzzle_x,
            "y": muzzle_y,
            "dx": math.cos(angle) * weapon["bullet_speed"],
            "dy": math.sin(angle) * weapon["bullet_speed"],
            "damage": upgraded_weapon_damage(),
            "life": int(weapon["range"] / weapon["bullet_speed"]),
            "radius": 4
        })

    muzzle_flashes[:] = [3]
    create_particles(muzzle_x, muzzle_y, YELLOW, 4)


def update_enemies_upgraded():
    global player_health, game_over

    for enemy in enemies:
        rect = enemy["rect"]
        dx = torus_delta(player.centerx, rect.centerx, WIDTH)
        dy = torus_delta(player.centery, rect.centery, HEIGHT - 285)
        distance = math.hypot(dx, dy)

        # Give enemies slightly different behavior.
        preferred = 58 if enemy["name"] == "Goblin" else 72
        if enemy["name"] == "Demon":
            preferred = 48

        if distance > preferred and distance != 0:
            speed = enemy["speed"]
            # Higher levels make enemies more persistent, but keep movement readable.
            if level >= 10:
                speed *= min(1.35, 1 + (level - 10) * 0.006)
            rect.x += int(dx / distance * speed)
            rect.y += int(dy / distance * speed)
            wrap_position(rect)

        # Enemy separation so a crowd does not become one giant stack.
        for other in enemies:
            if other is enemy:
                continue
            ox = rect.centerx - other["rect"].centerx
            oy = rect.centery - other["rect"].centery
            close = math.hypot(ox, oy)
            if 0 < close < 38:
                rect.x += int(ox / close * 0.8)
                rect.y += int(oy / close * 0.8)

        if distance <= 65:
            enemy["attack_timer"] -= 1
            if enemy["attack_timer"] <= 0:
                damage_player(enemy["damage"])
                enemy["attack_timer"] = max(28, 70 - level // 2)


def update_boss_upgraded():
    global boss, player_health, game_over, screen_shake

    if boss is None:
        return

    rect = boss["rect"]
    ratio = boss["health"] / max(1, boss["max_health"])
    phase = 1 if ratio > 0.60 else 2 if ratio > 0.30 else 3
    boss["phase"] = phase

    # Boss becomes faster in later phases.
    phase_speed = boss["speed"] * (1.0 if phase == 1 else 1.25 if phase == 2 else 1.5)
    dx = torus_delta(player.centerx, rect.centerx, WIDTH)
    dy = torus_delta(player.centery, rect.centery, HEIGHT - 285)
    distance = math.hypot(dx, dy)

    if distance > 100 and distance != 0:
        rect.x += int(dx / distance * phase_speed)
        rect.y += int(dy / distance * phase_speed)
        wrap_position(rect)
    else:
        boss["attack_timer"] -= 1
        if boss["attack_timer"] <= 0:
            boss_damage = int(boss["damage"] * (1.0 if phase == 1 else 1.2 if phase == 2 else 1.45))
            damage_player(boss_damage)
            boss["attack_timer"] = max(25, 65 - level // 3)

    # Phase 2/3 reinforcement waves.
    if phase >= 2:
        boss["reinforce_timer"] = boss.get("reinforce_timer", 150) - 1
        if boss["reinforce_timer"] <= 0 and len(enemies) < 5 + level // 3:
            create_enemy()
            if phase == 3:
                create_enemy()
            boss["reinforce_timer"] = max(90, 180 - level * 2)
            notify("BOSS CALLED REINFORCEMENTS!", RED, 100)


def start_next_level_upgraded():
    global level, boss, player_health, player_max_health
    global player_level, level_message, level_message_timer, coins
    global enemies_defeated_this_level, mission_complete_timer
    global armor, stamina, bombs

    level += 1
    enemies_defeated_this_level = 0
    mission_complete_timer = 0
    mission_crates.clear()

    player_max_health += 10
    player_health = player_max_health
    armor = min(armor_max, armor + 15)
    stamina = stamina_max

    if level % 3 == 0:
        player_level += 1
        player_max_health += 20
        player_health = player_max_health
        armor = armor_max
        notify(f"PLAYER LEVEL UP! LEVEL {player_level}", YELLOW, 180)

    # Small bomb reward every few levels.
    if level % 4 == 0:
        bombs = min(6, bombs + 1)

    level_coin_reward = 25 + level * 5
    coins += level_coin_reward
    create_coin_text(player.centerx, player.y - 100, level_coin_reward)

    if level % 5 == 0:
        enemies.clear()
        boss = create_boss()
        boss["phase"] = 1
        boss["reinforce_timer"] = 150
        level_message = f"BOSS LEVEL {level}!"
    else:
        boss = None
        spawn_level_enemies()
        spawn_pickups()
        level_message = f"LEVEL {level}"

    level_message_timer = 180
    create_guided_mission()
    notify(f"NEW MISSION: {mission}", CYAN, 180)


def draw_minimap_upgraded():
    map_w, map_h = 235, 145
    map_x, map_y = WIDTH - map_w - 18, 18
    pygame.draw.rect(screen, (15, 20, 24), (map_x, map_y, map_w, map_h), border_radius=8)
    pygame.draw.rect(screen, GRAY, (map_x, map_y, map_w, map_h), 2, border_radius=8)

    scale_x, scale_y = map_w / WIDTH, map_h / HEIGHT
    for wall in MAP_WALLS:
        r = pygame.Rect(map_x + int(wall.x * scale_x), map_y + int(wall.y * scale_y), max(2, int(wall.width * scale_x)), max(2, int(wall.height * scale_y)))
        pygame.draw.rect(screen, (80, 85, 88), r)

    for item in mission_crates:
        pygame.draw.circle(screen, YELLOW, (map_x + int(item["rect"].centerx * scale_x), map_y + int(item["rect"].centery * scale_y)), 3)

    for item in pickups:
        pygame.draw.circle(screen, GREEN, (map_x + int(item["rect"].centerx * scale_x), map_y + int(item["rect"].centery * scale_y)), 2)

    for enemy in enemies:
        pygame.draw.circle(screen, RED, (map_x + int(enemy["rect"].centerx * scale_x), map_y + int(enemy["rect"].centery * scale_y)), 2)

    if boss is not None:
        pygame.draw.circle(screen, ORANGE, (map_x + int(boss["rect"].centerx * scale_x), map_y + int(boss["rect"].centery * scale_y)), 5)

    objective = get_objective_position()
    if objective:
        pygame.draw.circle(screen, CYAN, (map_x + int(objective[0] * scale_x), map_y + int(objective[1] * scale_y)), 5, 2)

    pygame.draw.circle(screen, WHITE, (map_x + int(player.centerx * scale_x), map_y + int(player.centery * scale_y)), 4)
    title = small_font.render("TACTICAL MAP", True, WHITE)
    screen.blit(title, (map_x + 8, map_y + 5))


def draw_ui_upgraded():
    draw_health_bar(25, 25, 280, 22, player_health, player_max_health)
    screen.blit(small_font.render(f"HP {player_health}/{player_max_health}", True, WHITE), (30, 49))

    pygame.draw.rect(screen, DARK_GRAY, (25, 73, 280, 13))
    pygame.draw.rect(screen, CYAN, (25, 73, int(280 * stamina / stamina_max), 13))
    screen.blit(small_font.render(f"STAMINA {int(stamina)}", True, WHITE), (30, 88))

    pygame.draw.rect(screen, DARK_GRAY, (25, 113, 280, 13))
    pygame.draw.rect(screen, BLUE, (25, 113, int(280 * armor / armor_max), 13))
    screen.blit(small_font.render(f"ARMOR {armor}/{armor_max}", True, WHITE), (30, 128))

    screen.blit(font.render(f"WORLD {level}", True, CYAN), (330, 25))
    screen.blit(font.render(f"PLAYER LV {player_level}", True, YELLOW), (330, 55))
    screen.blit(small_font.render(f"COINS: {coins}   XP: {experience}", True, WHITE), (330, 88))

    weapon = weapons[current_weapon]
    wlevel = weapon_levels[current_weapon]
    screen.blit(font.render(f"{weapon['name']}  LV {wlevel}", True, weapon["color"]), (700, 25))
    screen.blit(small_font.render(f"DAMAGE {upgraded_weapon_damage()}  |  UPGRADE {weapon_upgrade_cost[current_weapon]}C [U]", True, WHITE), (700, 55))

    # Ammo values from the original game.
    if "ammo" in globals() and current_weapon in ammo:
        screen.blit(small_font.render(f"AMMO {ammo[current_weapon]}/{reserve_ammo[current_weapon]}", True, YELLOW), (700, 82))
        if reloading:
            screen.blit(small_font.render("RELOADING...", True, ORANGE), (700, 105))

    status = "READY" if bomb_cooldown == 0 else "RECHARGING"
    screen.blit(small_font.render(f"BOMBS {bombs} [B] {status}", True, ORANGE), (700, 108))

    controls = small_font.render("WASD Move | SHIFT Sprint | Mouse Shoot | R Reload | E Special | B Bomb | U Upgrade | P Pause", True, WHITE)
    screen.blit(controls, (25, HEIGHT - 27))


def draw_boss_phase():
    if boss is None:
        return
    phase = boss.get("phase", 1)
    label = f"ELDER DEMON  -  PHASE {phase}"
    color = PURPLE if phase == 1 else ORANGE if phase == 2 else RED
    image = font.render(label, True, color)
    screen.blit(image, (WIDTH // 2 - image.get_width() // 2, 205))


def draw_pause():
    if not paused:
        return
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(190)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))
    title = huge_font.render("PAUSED", True, CYAN)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 260))
    text = font.render("Press P to continue", True, WHITE)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 350))




# ============================================================
# AMMO + RELOAD UPGRADE
# ============================================================
ammo_capacity = {"pistol": 12, "smg": 30, "shotgun": 6, "rifle": 30, "sniper": 5}
ammo = dict(ammo_capacity)
reserve_ammo = {"pistol": 60, "smg": 120, "shotgun": 36, "rifle": 120, "sniper": 25}
reload_time = {"pistol": 55, "smg": 65, "shotgun": 75, "rifle": 70, "sniper": 90}
reloading = False
reload_timer = 0


def reload_weapon_upgraded():
    global reloading, reload_timer
    if reloading:
        return
    if ammo[current_weapon] >= ammo_capacity[current_weapon]:
        return
    if reserve_ammo[current_weapon] <= 0:
        notify("NO RESERVE AMMO", RED)
        return
    reloading = True
    reload_timer = reload_time[current_weapon]
    notify("RELOADING...", YELLOW, 60)


def update_reload():
    global reloading, reload_timer
    if not reloading:
        return
    reload_timer -= 1
    if reload_timer <= 0:
        needed = ammo_capacity[current_weapon] - ammo[current_weapon]
        loaded = min(needed, reserve_ammo[current_weapon])
        ammo[current_weapon] += loaded
        reserve_ammo[current_weapon] -= loaded
        reloading = False
        notify("RELOADED", GREEN, 70)


def spawn_bullet_final():
    global attack_timer
    if reloading:
        return
    if ammo[current_weapon] <= 0:
        reload_weapon_upgraded()
        return

    weapon = weapons[current_weapon]
    if attack_timer > 0:
        return

    ammo[current_weapon] -= 1
    attack_timer = weapon["cooldown"]
    mx, my = pygame.mouse.get_pos()
    base_angle = math.atan2(my - player.centery, mx - player.centerx)
    muzzle_x = player.centerx + math.cos(base_angle) * 30
    muzzle_y = player.centery + math.sin(base_angle) * 30

    for _ in range(weapon["pellets"]):
        angle = base_angle + random.uniform(-weapon["spread"], weapon["spread"])
        bullets.append({
            "x": muzzle_x,
            "y": muzzle_y,
            "dx": math.cos(angle) * weapon["bullet_speed"],
            "dy": math.sin(angle) * weapon["bullet_speed"],
            "damage": upgraded_weapon_damage(),
            "life": int(weapon["range"] / weapon["bullet_speed"]),
            "radius": 4
        })

    muzzle_flashes[:] = [3]
    create_particles(muzzle_x, muzzle_y, YELLOW, 4)


def move_player_final():
    global stamina, is_sprinting
    if game_over or paused:
        return

    keys = pygame.key.get_pressed()
    wants_to_sprint = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
    is_sprinting = wants_to_sprint and stamina > 0.5
    speed = sprint_speed if is_sprinting else player_speed

    dx = 0
    dy = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]: dx -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx += speed
    if keys[pygame.K_UP] or keys[pygame.K_w]: dy -= speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]: dy += speed

    if dx != 0 and dy != 0:
        dx *= 0.707
        dy *= 0.707

    player.x += int(dx)
    player.y += int(dy)
    wrap_position(player)


spawn_bullet = spawn_bullet_final
player_attack = spawn_bullet_final
move_player = move_player_final

# Replace the original functions with upgraded versions.
spawn_bullet = spawn_bullet_final
player_attack = spawn_bullet_final
update_enemies = update_enemies_upgraded
update_boss = update_boss_upgraded
start_next_level = start_next_level_upgraded
draw_minimap = draw_minimap_upgraded



# Make restart reset the new systems too.
_original_restart_game = restart_game

def restart_game():
    global armor, stamina, paused, weapon_levels, weapon_upgrade_cost
    global ammo, reserve_ammo, reloading, reload_timer
    _original_restart_game()
    armor = armor_max
    stamina = stamina_max
    paused = False
    reloading = False
    reload_timer = 0
    ammo = dict(ammo_capacity)
    reserve_ammo = {"pistol": 60, "smg": 120, "shotgun": 36, "rifle": 120, "sniper": 25}
    mission_crates.clear()
    pickups.clear()
    notifications.clear()
    for name in weapons:
        weapon_levels[name] = 1
        weapon_upgrade_cost[name] = 100
    spawn_pickups()
    create_guided_mission()


# Start the upgraded world state.
ammo = dict(ammo_capacity)
reserve_ammo = {"pistol": 60, "smg": 120, "shotgun": 36, "rifle": 120, "sniper": 25}
reloading = False
reload_timer = 0
armor = armor_max
stamina = stamina_max
spawn_level_enemies()
spawn_pickups()
create_guided_mission()

running = True


while running:
    clock.tick(FPS)
    animation_timer += 1

    # ========================================================
    # EVENT HANDLING
    # ========================================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
            continue

        # ----------------------------------------------------
        # START MENU
        # ----------------------------------------------------

        if main_menu:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                play_button, settings_button, quit_button = draw_main_menu()

                if play_button.collidepoint(event.pos):
                    main_menu = False

                elif settings_button.collidepoint(event.pos):
                    open_settings(False)

                elif quit_button.collidepoint(event.pos):
                    running = False

            continue

        # ----------------------------------------------------
        # SETTINGS MENU
        # ----------------------------------------------------

        if settings_open:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    close_settings()

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                (
                    music_button,
                    volume_down_button,
                    volume_up_button,
                    fullscreen_button,
                    back_button
                ) = draw_settings_menu()

                if music_button.collidepoint(event.pos):

                    music_enabled = not music_enabled
                    apply_music_settings()

                elif volume_down_button.collidepoint(event.pos):

                    music_volume = max(
                        0.0,
                        round(music_volume - 0.1, 1)
                    )
                    apply_music_settings()

                elif volume_up_button.collidepoint(event.pos):

                    music_volume = min(
                        1.0,
                        round(music_volume + 0.1, 1)
                    )
                    apply_music_settings()

                elif fullscreen_button.collidepoint(event.pos):

                    toggle_fullscreen()

                elif back_button.collidepoint(event.pos):

                    close_settings()

            continue

        # ----------------------------------------------------
        # GAME EVENTS
        # ----------------------------------------------------

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                open_settings(True)

            elif event.key == pygame.K_p and not game_over:
                paused = not paused

            elif game_over:

                if event.key == pygame.K_r:
                    restart_game()
                    armor = armor_max
                    stamina = stamina_max
                    spawn_pickups()
                    create_guided_mission()

            elif not paused:

                if event.key == pygame.K_e:
                    special_attack()

                elif event.key == pygame.K_b:
                    use_bomb()

                elif event.key == pygame.K_u:
                    buy_weapon_upgrade()

                elif event.key == pygame.K_r:
                    reload_weapon_upgraded()

                elif event.key == pygame.K_1:
                    current_weapon = "pistol"

                elif event.key == pygame.K_2:
                    current_weapon = "smg"

                elif event.key == pygame.K_3:
                    current_weapon = "shotgun"

                elif event.key == pygame.K_4:
                    current_weapon = "rifle"

                elif event.key == pygame.K_5:
                    current_weapon = "sniper"

        elif event.type == pygame.MOUSEBUTTONDOWN:

            # Mouse clicks are gameplay controls.
            if event.button == 1:

                if game_over:

                    if play_again_button.collidepoint(event.pos):
                        restart_game()
                        armor = armor_max
                        stamina = stamina_max
                        spawn_pickups()
                        create_guided_mission()

                    elif exit_button.collidepoint(event.pos):
                        running = False

                elif not paused:

                    mouse_held = True
                    player_attack()

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:
                mouse_held = False

    # ========================================================
    # GAME UPDATE
    # ========================================================

    if not game_over and not paused and not settings_open and not main_menu:

        # Sprint stamina.
        keys = pygame.key.get_pressed()

        sprinting_now = (
            (keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT])
            and stamina > 0
        )

        is_sprinting = sprinting_now

        if sprinting_now:
            stamina = max(0, stamina - 1.15)
        else:
            stamina = min(stamina_max, stamina + 0.65)

        if mouse_held:
            player_attack()

        move_player()
        update_enemies()
        update_boss()
        update_bullets()
        update_bombs()      
        update_reload()
        update_pickups()
        update_mission_crates()
        update_guided_mission()

        update_particles()
        update_damage_texts()
        update_coin_texts()
        update_notifications()

        if muzzle_flashes:
            muzzle_flashes[0] -= 1

            if muzzle_flashes[0] <= 0:
                muzzle_flashes.clear()

        if attack_timer > 0:
            attack_timer = max(0, attack_timer - 16)

        if special_timer > 0:
            special_timer -= 1

        if level_message_timer > 0:
            level_message_timer -= 1

        if mission_complete_timer > 0:

            mission_complete_timer -= 1

            if mission_complete_timer <= 0:
                start_next_level()

    # ========================================================
    # DRAW
    # ========================================================

    if main_menu:

        draw_main_menu()

    elif settings_open:

        draw_settings_menu()

    else:

        draw_background()
        draw_mission_crates()
        draw_pickups()
        draw_player()

        for enemy in enemies:
            draw_enemy(enemy)

        draw_boss()
        draw_boss_phase()
        draw_bullets()
        draw_bombs()
        draw_particles()
        draw_damage_texts()
        draw_coin_texts()
        draw_ui_upgraded()
        draw_mission()
        draw_objective_guide()
        draw_minimap()
        draw_level_message()
        draw_notifications()
        draw_crosshair()

        if mission_complete_timer > 0:
            draw_mission_completed()

        if game_over:
            draw_game_over()

        draw_pause()

    pygame.display.flip()

pygame.quit()
sys.exit()
