import pygame
import random
import os

pygame.init()
pygame.mixer.init()



# WINDOW

WIDTH = 900
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Airstrike")

clock = pygame.time.Clock()
FPS = 60



# COLORS
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 50, 50)
GREEN = (50, 200, 70)
BLUE = (50, 120, 220)
YELLOW = (255, 220, 50)
GRAY = (150, 150, 150)
DARK_BLUE = (15, 30, 60)



# FONTS


font = pygame.font.Font(None, 40)
big_font = pygame.font.Font(None, 70)



# MUSIC


sound_enabled = True

# Background music for normal gameplay
music_file = "Background_song.wav"

# Music for Game Over only
game_over_music = "game over.wav"


# Start background music

def play_music():

    if sound_enabled and os.path.exists(music_file):

        pygame.mixer.music.load(music_file)

         #contiously play song
        pygame.mixer.music.play(-1)


# Stop music

def stop_music():

    pygame.mixer.music.stop()


# Play Game Over music

def play_game_over_music():

    if sound_enabled and os.path.exists(game_over_music):

        pygame.mixer.music.load(game_over_music)

        # Repeat the Game Over music
        pygame.mixer.music.play(0)



# HIGH SCORE
high_score_file = "highscore.txt"


def load_high_score():

    if os.path.exists(high_score_file):

        try:

            with open(high_score_file, "r") as file:

                return int(file.read())

        except:

            return 0

    return 0



def save_high_score(score):

    with open(high_score_file, "w") as file:

        file.write(str(score))


high_score = load_high_score()



# PLAYER
player = pygame.Rect(
    WIDTH // 2 - 25,
    HEIGHT - 100,
    50,
    60
)

player_speed = 18



# HEARTS / LIVES


# Start every new game with 5 lives
lives = 5

MAX_LIVES = 5



# BULLETS
bullets = []
bullet_speed = 8



# ENEMIES
enemies = []
enemy_speed = 3
enemy_timer = 0



# HEALTH POWER-UP
health_packs = []
health_pack_speed = 3

# Chance that a health point appears
# 2% on every enemy spawn cycle
HEALTH_SPAWN_CHANCE = 7



# DOUBLE SHOOT POWER-UP
double_shoot_packs = []
double_shoot_pack_speed = 3

DOUBLE_SHOOT_SPAWN_CHANCE = 2

double_shoot_active = False
double_shoot_timer = 0
DOUBLE_SHOOT_DURATION = 10


# EXPLOSIONS
explosions = []





# SCORE
score = 0



# DRAW PLAYER
def draw_player():

    x = player.x
    y = player.y

    # Plane body
    pygame.draw.polygon(
        screen,
        GRAY,
        [
            (x + 25, y),
            (x + 45, y + 50),
            (x + 25, y + 40),
            (x + 5, y + 50)
        ]
    )


    # Wings
    pygame.draw.polygon(
        screen,
        BLUE,
        [
            (x + 25, y + 15),
            (x, y + 45),
            (x + 20, y + 40),
            (x + 25, y + 30),
            (x + 30, y + 40),
            (x + 50, y + 45)
        ]
    )

    # Cockpit
    pygame.draw.circle(
        screen,
        YELLOW,
        (x + 25, y + 18),
        6
    )



# DRAW ENEMY
def draw_enemy(enemy):

    x = enemy.x
    y = enemy.y


    # Enemy body
    pygame.draw.polygon(
        screen,
        RED,
        [
            (x + 25, y),
            (x + 45, y + 45),
            (x + 25, y + 35),
            (x + 5, y + 45)
        ]
    )


    # Enemy wings
    pygame.draw.polygon(
        screen,
        (150, 30, 30),
        [
            (x + 25, y + 12),
            (x, y + 40),
            (x + 20, y + 35),
            (x + 25, y + 28),
            (x + 30, y + 35),
            (x + 50, y + 40)
        ]
    )



# DRAW BULLET
def draw_bullet(bullet):

    pygame.draw.rect(
        screen,
        YELLOW,
        bullet
    )



# DRAW HEART
def draw_heart(x, y, size=25):

    # Left part of the heart
    pygame.draw.circle(
        screen,
        RED,
        (x + size // 3, y + size // 3),
        size // 3
    )

    # Right part of the heart
    pygame.draw.circle(
        screen,
        RED,
        (x + (size * 2) // 3, y + size // 3),
        size // 3
    )


    # Bottom part of the heart
    pygame.draw.polygon(
        screen,
        RED,
        [
            (x, y + size // 3),
            (x + size, y + size // 3),
            (x + size // 2, y + size)
        ]
    )



# DRAW ALL HEARTS
def draw_lives():

    for i in range(MAX_LIVES):

        x = WIDTH - 180 + (i * 32)
        y = 20

        # Draw a filled heart when the life is available
        if i < lives:

            draw_heart(
                x,
                y,
                25
            )

        else:

            # Draw an empty heart when the life is lost
            pygame.draw.circle(
                screen,
                (80, 80, 80),
                (x + 8, y + 8),
                7,
                2
            )

            pygame.draw.circle(
                screen,
                (80, 80, 80),
                (x + 17, y + 8),
                7,
                2
            )

            pygame.draw.polygon(
                screen,
                (80, 80, 80),
                [
                    (x + 1, y + 9),
                    (x + 24, y + 9),
                    (x + 12, y + 25)
                ],
                2
            )

# DRAW HEALTH POWER-UP
def draw_health_pack(health_pack):

    x = health_pack.centerx
    y = health_pack.centery

    # Green circle
    pygame.draw.circle(
        screen,
        GREEN,
        (x, y),
        17
    )

    # White plus
    pygame.draw.rect(
        screen,
        WHITE,
        (x - 4, y - 11, 8, 22)
    )

    pygame.draw.rect(
        screen,
        WHITE,
        (x - 11, y - 4, 22, 8)
    )



# DRAW DOUBLE SHOOT POWER-UP
def draw_double_shoot_pack(double_shoot_pack):

    x = double_shoot_pack.centerx
    y = double_shoot_pack.centery

    # Blue circle
    pygame.draw.circle(
        screen,
        BLUE,
        (x, y),
        19
    )

    # 2X text
    power_font = pygame.font.Font(None, 28)

    text = power_font.render(
        "2X",
        True,
        WHITE
    )

    screen.blit(
        text,
        text.get_rect(
            center=(x, y)
        )
    )            


# EXPLOSION
def create_explosion(x, y):

    explosions.append({
        "x": x,
        "y": y,
        "radius": 5
    })


def draw_explosions():

    for explosion in explosions:

        pygame.draw.circle(
            screen,
            RED,
            (
                explosion["x"],
                explosion["y"]
            ),
            explosion["radius"]
        )

        pygame.draw.circle(
            screen,
            YELLOW,
            (
                explosion["x"],
                explosion["y"]
            ),
            max(
                1,
                explosion["radius"] // 2
            )
        )


def update_explosions():

    for explosion in explosions[:]:

        explosion["radius"] += 3

        if explosion["radius"] > 35:

            explosions.remove(explosion)



# BUTTON
def draw_button(text, rect, color):

    mouse = pygame.mouse.get_pos()

    button_color = color

    if rect.collidepoint(mouse):

        button_color = tuple(
            min(255, value + 30)
            for value in color
        )

    pygame.draw.rect(
        screen,
        button_color,
        rect
    )

    pygame.draw.rect(
        screen,
        WHITE,
        rect,
        2
    )

    text_image = font.render(
        text,
        True,
        WHITE
    )

    screen.blit(
        text_image,
        text_image.get_rect(
            center=rect.center
        )
    )



# MAIN MENU
def main_menu():

    global sound_enabled

    play_button = pygame.Rect(
        300,
        220,
        300,
        55
    )

    sound_button = pygame.Rect(
        300,
        290,
        300,
        55
    )

    highscore_button = pygame.Rect(
        300,
        360,
        300,
        55
    )

    exit_button = pygame.Rect(
        300,
        430,
        300,
        55
    )

    while True:

        screen.fill(DARK_BLUE)

        title = big_font.render(
            "AIRSTRIKE",
            True,
            WHITE
        )

        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, 100)
            )
        )

        draw_button(
            "PLAY",
            play_button,
            GREEN
        )

        if sound_enabled:

            sound_text = "SOUND: ON"

        else:

            sound_text = "SOUND: OFF"

        draw_button(
            sound_text,
            sound_button,
            BLUE
        )

        draw_button(
            "HIGH SCORE",
            highscore_button,
            YELLOW
        )

        draw_button(
            "EXIT",
            exit_button,
            RED
        )

        record_text = font.render(
            f"Record: {high_score}",
            True,
            WHITE
        )

        screen.blit(
            record_text,
            (20, 20)
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                # Start the game
                if play_button.collidepoint(event.pos):

                    reset_game()

                    return


                # Toggle sound
                if sound_button.collidepoint(event.pos):

                    sound_enabled = not sound_enabled

                    if sound_enabled:

                        play_music()

                    else:

                        stop_music()


                # Open high score screen
                if highscore_button.collidepoint(event.pos):

                    high_score_screen()

                # Exit the game
                if exit_button.collidepoint(event.pos):

                    pygame.quit()
                    quit()

        clock.tick(FPS)



# HIGH SCORE SCREEN
def high_score_screen():

    global high_score

    reset_highscore_button = pygame.Rect(300, 370, 300, 55)
    back_button = pygame.Rect(300, 450, 300, 55)

    while True:

        screen.fill(DARK_BLUE)

        title = big_font.render("HIGH SCORE", True, YELLOW)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 130)))

        score_text = big_font.render(str(high_score), True, WHITE)
        screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, 280)))

        draw_button("RESET HIGH SCORE", reset_highscore_button, RED)
        draw_button("BACK", back_button, BLUE)

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Reset high score
                if reset_highscore_button.collidepoint(event.pos):

                    high_score = 0

                    save_high_score(high_score)


                if back_button.collidepoint(event.pos):

                    return

        clock.tick(FPS)



# RESET GAME
def reset_game():

    global player
    global bullets
    global health_packs
    global double_shoot_packs
    global enemies
    global explosions
    global score
    global lives
    global enemy_timer
    global double_shoot_active
    global double_shoot_timer

    player = pygame.Rect(
        WIDTH // 2 - 25,
        HEIGHT - 100,
        50,
        60
    )

    bullets = []

    enemies = []

    health_packs = []           
    double_shoot_packs = []  

    explosions = []

    score = 0

    lives = 5

    enemy_timer = 0

    double_shoot_active = False  
    double_shoot_timer = 0      

    # Reset lives to 5 for every new game
    lives = 5

    enemy_timer = 0



# PAUSE MENU
def pause_menu():

    global sound_enabled

    resume_button = pygame.Rect(
        300,
        200,
        300,
        55
    )

    restart_button = pygame.Rect(
        300,
        270,
        300,
        55
    )

    sound_button = pygame.Rect(
        300,
        340,
        300,
        55
    )

    menu_button = pygame.Rect(
        300,
        410,
        300,
        55
    )

    while True:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(180)

        overlay.fill(BLACK)

        screen.blit(
            overlay,
            (0, 0)
        )

        title = big_font.render(
            "PAUSED",
            True,
            WHITE
        )

        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, 100)
            )
        )

        draw_button(
            "RESUME",
            resume_button,
            GREEN
        )

        draw_button(
            "RESTART",
            restart_button,
            YELLOW
        )

        if sound_enabled:
            sound_text = "SOUND: ON"

        else:

            sound_text = "SOUND: OFF"

        draw_button(
            sound_text,
            sound_button,
            BLUE
        )

        draw_button(
            "MAIN MENU",
            menu_button,
            RED
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                # Resume the game
                if resume_button.collidepoint(event.pos):

                    return "resume"

                # Restart the game
                if restart_button.collidepoint(event.pos):

                    reset_game()

                    return "restart"

                # Toggle sound
                if sound_button.collidepoint(event.pos):

                    sound_enabled = not sound_enabled

                    if sound_enabled:

                        play_music()

                    else:

                        stop_music()

                # Return to main menu
                if menu_button.collidepoint(event.pos):
                    stop_music()

                    return "menu"

        clock.tick(FPS)



# GAME OVER
def game_over_screen():
    global high_score


    # Stop the normal background music
    stop_music()

    # Play my.wav only on the Game Over screen
    play_game_over_music()


    # Check for a new high score
    new_high_score = False

    if score > high_score:

        high_score = score

        save_high_score(high_score)

        new_high_score = True


    # Buttons
    restart_button = pygame.Rect(
        300,
        380,
        300,
        55
    )

    menu_button = pygame.Rect(
        300,
        450,
        300,
        55
    )

    while True:

        screen.fill(BLACK)

        title = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, 130)
            )
        )

        score_text = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(
            score_text,
            score_text.get_rect(
                center=(WIDTH // 2, 220)
            )
        )

        high_text = font.render(
            f"High Score: {high_score}",
            True,
            YELLOW
        )

        screen.blit(
            high_text,
            high_text.get_rect(
                center=(WIDTH // 2, 270)
            )
        )


        # Display new high score message
        if new_high_score:

            new_text = font.render(
                "NEW HIGH SCORE!",
                True,
                GREEN
            )

            screen.blit(
                new_text,
                new_text.get_rect(
                    center=(WIDTH // 2, 320)
                )
            )

        # Restart button
        draw_button(
            "RESTART",
            restart_button,
            GREEN
        )

        # Main menu button
        draw_button(
            "MAIN MENU",
            menu_button,
            BLUE
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:


                # Restart the game
                if restart_button.collidepoint(event.pos):

                    stop_music()

                    reset_game()

                    # Start the background music again
                    play_music()

                    return "restart"


                # Return to main menu
                if menu_button.collidepoint(event.pos):

                    stop_music()

                    return "menu"

        clock.tick(FPS)


# GAME
def game():

    global score
    global lives
    global enemy_timer
    global double_shoot_active
    global double_shoot_timer



    # Start the background music
    play_music()

    while True:

        
        # EVENTS
        
        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                quit()


            # Keyboard events
            if event.type == pygame.KEYDOWN:

                # Pause the game
                if event.key == pygame.K_p:

                    result = pause_menu()

                    if result == "menu":

                        return

                    if result == "restart":

                        return game()


                # Shoot a bullet
                if event.key == pygame.K_SPACE:

                    # Normal single shot
                    if not double_shoot_active:

                        bullet = pygame.Rect(
                            player.centerx - 4,
                            player.y - 15,
                            8,
                            15
                        )

                        bullets.append(bullet)

                    # Double shot
                    else:

                        left_bullet = pygame.Rect(
                            player.centerx - 18,
                            player.y - 15,
                            8,
                            15
                        )

                        right_bullet = pygame.Rect(
                            player.centerx + 10,
                            player.y - 15,
                            8,
                            15
                        )

                        bullets.append(left_bullet)
                        bullets.append(right_bullet)

        # PLAYER MOVEMENT
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:

            player.x -= player_speed

        if keys[pygame.K_RIGHT]:

            player.x += player_speed

        if keys[pygame.K_UP]:

            player.y -= player_speed

        if keys[pygame.K_DOWN]:

            player.y += player_speed


        # Keep the player inside the scree
        if player.left < 0:

            player.left = 0

        if player.right > WIDTH:

            player.right = WIDTH

        if player.top < 70:

            player.top = 70

        if player.bottom > HEIGHT:

            player.bottom = HEIGHT

        
        # BULLETS
        

        for bullet in bullets[:]:

            bullet.y -= bullet_speed

            if bullet.bottom < 0:

                bullets.remove(bullet)

        
        # ENEMY SPAWN
        enemy_timer += 1

        if enemy_timer > 45:

            enemy_timer = 0

            enemy = pygame.Rect(
                random.randint(0, WIDTH - 50),
                -60,
                50,
                50
            )

            enemies.append(enemy)

    
        # INDEPENDENT HEALTH POWER-UP SPAWN
        if random.randint(1, 1000) <= HEALTH_SPAWN_CHANCE:

            health_pack = pygame.Rect(
                random.randint(20, WIDTH - 50),
                -40,
                30,
                30
            )

            health_packs.append(health_pack)


        # INDEPENDENT DOUBLE SHOOT POWER-UP SPAWN
        if random.randint(1, 1000) <= DOUBLE_SHOOT_SPAWN_CHANCE:

            double_shoot_pack = pygame.Rect(
                random.randint(20, WIDTH - 50),
                -40,
                38,
                38
            )

            double_shoot_packs.append(double_shoot_pack)

        # ENEMY MOVEMENT
        for enemy in enemies[:]:

            enemy.y += enemy_speed

            # Enemy escaped from the bottom
            if enemy.top > HEIGHT:

                enemies.remove(enemy)

                # Lose one heart
                lives -= 1

    
        # HEALTH POWER-UP MOVEMENT
        for health_pack in health_packs[:]:

            health_pack.y += health_pack_speed

            # Remove if outside screen
            if health_pack.top > HEIGHT:

                health_packs.remove(health_pack)

            # Player collects health
            elif player.colliderect(health_pack):

                health_packs.remove(health_pack)

                # Maximum 5 hearts
                if lives < MAX_LIVES:

                    lives += 1


        # DOUBLE SHOOT POWER-UP MOVEMENT
        for double_shoot_pack in double_shoot_packs[:]:

            double_shoot_pack.y += double_shoot_pack_speed

            # Remove if outside screen
            if double_shoot_pack.top > HEIGHT:

                double_shoot_packs.remove(double_shoot_pack)

            # Player collects double shoot
            elif player.colliderect(double_shoot_pack):

                double_shoot_packs.remove(double_shoot_pack)

                double_shoot_active = True

                double_shoot_timer = DOUBLE_SHOOT_DURATION


        # DOUBLE SHOOT TIMER
        if double_shoot_active:

            double_shoot_timer -= 1 / FPS

            if double_shoot_timer <= 0:

                double_shoot_timer = 0

                double_shoot_active = False

        

        
        # BULLET VS ENEMY COLLISION
        for bullet in bullets[:]:

            for enemy in enemies[:]:

                if bullet.colliderect(enemy):

                    if bullet in bullets:

                        bullets.remove(bullet)

                    if enemy in enemies:

                        enemies.remove(enemy)

                    create_explosion(
                        enemy.centerx,
                        enemy.centery
                    )

                    # Destroying an enemy gives 100 points
                    score += 100

                    break

        
        # PLAYER VS ENEMY COLLISION
        for enemy in enemies[:]:

            if player.colliderect(enemy):

                enemies.remove(enemy)

                create_explosion(
                    player.centerx,
                    player.centery
                )

                # Lose one heart
                lives -= 1

        
        # EXPLOSIONS
        

        update_explosions()

        
        # GAME OVER
        

        if lives <= 0:

            result = game_over_screen()

            if result == "restart":

                return game()

            if result == "menu":

                return

        
        # DRAW
        screen.fill(DARK_BLUE)

        # Background
        for y in range(0, HEIGHT, 50):

            pygame.draw.line(
                screen,
                (20, 50, 80),
                (0, y),
                (WIDTH, y)
            )

        # Player
        draw_player()

        # Bullets``
        for bullet in bullets:

            draw_bullet(bullet)

        # Enemies
        for enemy in enemies:

            draw_enemy(enemy)

        # Explosions
        draw_explosions()

        #Health/Double-shoot packs
        for health_pack in health_packs:
            draw_health_pack(health_pack)

        for double_shoot_pack in double_shoot_packs:
            draw_double_shoot_pack(double_shoot_pack)

        # Score
        score_text = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(
            score_text,
            (20, 15)
        )

        # High score
        high_text = font.render(
            f"High: {high_score}",
            True,
            YELLOW
        )

        screen.blit(
            high_text,
            (20, 50)
        )

         # Double shoot status
        if double_shoot_active:

            double_text = font.render(
                f"DOUBLE SHOOT: {int(double_shoot_timer)}s",
                True,
                BLUE
            )

            screen.blit(
                double_text,
                (20, 85)
            )


        # Hearts
        draw_lives()

        # Controls
        controls = pygame.font.Font(
            None,
            25
        ).render(
            "Arrow Keys = Move | SPACE = Shoot | P = Pause",
            True,
            WHITE
        )

        screen.blit(
            controls,
            (WIDTH // 2 - 190, HEIGHT - 25)
        )

        # Update the display
        pygame.display.update()

        clock.tick(FPS)



# MAIN
while True:

    main_menu()

    game()