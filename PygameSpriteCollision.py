import random 
import pygame

movement_speed = 5
fontsize = 70
screen_width = 500
screen_height = 400

pygame.init()
bg = pygame.transform.scale(pygame.image.load("MarioBG.png"), (screen_width, screen_height))
font = pygame.font.SysFont("Times New Roman", fontsize)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill((255, 255, 255))
        pygame.draw.rect(self.image, color, [0, 0, width, height])
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, screen_width - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, screen_height - self.rect.height), 0)

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Sprite Collision Example")
all_sprites = pygame.sprite.Group()

sprite1 = Sprite((255, 255, 0), 50, 50)
sprite1.rect.x = random.randint(0, screen_width - sprite1.rect.width)
sprite1.rect.y = random.randint(0, screen_height - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2 = Sprite((255, 0, 0), 50, 50)
sprite2.rect.x = random.randint(0, screen_width - sprite2.rect.width)
sprite2.rect.y = random.randint(0, screen_height - sprite2.rect.height)
all_sprites.add(sprite2)

running = True
clock = pygame.time.Clock()
won = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not won:
        keys = pygame.key.get_pressed()
        x_change = 0
        y_change = 0
        if keys[pygame.K_LEFT]:
            x_change = -movement_speed
        if keys[pygame.K_RIGHT]:
            x_change = movement_speed
        if keys[pygame.K_UP]:
            y_change = -movement_speed
        if keys[pygame.K_DOWN]:
            y_change = movement_speed

        sprite1.move(x_change, y_change)

        if pygame.sprite.collide_rect(sprite1, sprite2):
            won = True

    screen.blit(bg, (0, 0))
    all_sprites.draw(screen)

    if won:
        win_text = font.render("You Win!", True, (0, 0, 0))
        screen.blit(win_text, (screen_width // 2 - win_text.get_width() // 2, screen_height // 2 - win_text.get_height() // 2))
    pygame.display.flip()
    clock.tick(90)

pygame.quit()