import pygame
import random

pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Good Flowers")

# Load background
bg_image = pygame.image.load("background.png")

# Load flowers
good_flowers = [
    pygame.image.load(f"good_flower{i}.png") for i in range(1, 6)
]
bad_flower = pygame.image.load("bad_flower.png")

# Load heart
heart_img = pygame.image.load("heart.png")
heart_img = pygame.transform.scale(heart_img, (25, 25))

# Font
pixel_font = pygame.font.Font(None, 40)  # You can use a pixel-style .ttf if you have one
big_font = pygame.font.Font(None, 60)

# Game variables
paddle_width, paddle_height = 100, 10
paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 20
paddle_speed = 7

falling_objects = []
obj_size = 30
fall_speed = 5

score = 0
lives = 3
game_over = False
start_game = False

clock = pygame.time.Clock()


def create_object():
    x = random.randint(0, WIDTH - obj_size)
    y = 0
    if random.random() < 0.75:
        img = random.choice(good_flowers)
        obj_type = "good"
    else:
        img = bad_flower
        obj_type = "bad"
    return {"x": x, "y": y, "type": obj_type, "img": img}


def draw_text(text, font, color, x, y, center=False):
    surface = font.render(text, True, color)
    rect = surface.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surface, rect)


def draw_hearts(surface, lives, x, y):
    for i in range(lives):
        surface.blit(heart_img, (x + i * 30, y))


def draw_start_screen():
    screen.blit(bg_image, (0, 0))
    draw_text("Catch the Good Flowers", big_font, (255, 255, 255), WIDTH // 2, HEIGHT // 2 - 100, center=True)

    # Draw Start Button
    button_rect = pygame.Rect(WIDTH // 2 - 75, HEIGHT // 2, 150, 50)
    pygame.draw.rect(screen, (255, 255, 255), button_rect)
    draw_text("START", pixel_font, (0, 0, 0), WIDTH // 2, HEIGHT // 2 + 25, center=True)

    return button_rect


# Main loop
while True:
    screen.fill((0, 0, 0))

    if not start_game:
        start_button_rect = draw_start_screen()
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if start_button_rect.collidepoint(event.pos):
                    start_game = True
                    falling_objects.append(create_object())
    elif game_over:
        screen.blit(bg_image, (0, 0))
        draw_text("GAME OVER", big_font, (255, 0, 0), WIDTH // 2, HEIGHT // 2 - 20, center=True)
        draw_text(f"Final Score: {score}", pixel_font, (255, 255, 255), WIDTH // 2, HEIGHT // 2 + 30, center=True)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
    else:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        # Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            paddle_x -= paddle_speed
        if keys[pygame.K_RIGHT]:
            paddle_x += paddle_speed
        paddle_x = max(0, min(WIDTH - paddle_width, paddle_x))

        # Update objects
        for obj in falling_objects:
            obj["y"] += fall_speed

            if paddle_y < obj["y"] + obj_size < paddle_y + paddle_height and \
               paddle_x < obj["x"] + obj_size and obj["x"] < paddle_x + paddle_width:
                if obj["type"] == "good":
                    score += 1
                else:
                    lives -= 1
                    if lives <= 0:
                        game_over = True
                obj.update(create_object())
            elif obj["y"] > HEIGHT:
                obj.update(create_object())

        # Draw everything
        screen.blit(bg_image, (0, 0))
        pygame.draw.rect(screen, (255, 255, 255), (paddle_x, paddle_y, paddle_width, paddle_height))
        for obj in falling_objects:
            screen.blit(obj["img"], (obj["x"], obj["y"]))
        draw_text(f"Score: {score}", pixel_font, (255, 255, 255), 10, 10)
        draw_hearts(screen, lives, WIDTH - 90, 10)

        pygame.display.flip()
