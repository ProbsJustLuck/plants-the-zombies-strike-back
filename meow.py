import pygame

pygame.init()
screen = pygame.display.set_mode((800, 400))

clock = pygame.time.Clock()

game_font = pygame.font.Font("assets/font/Pixeltype.ttf", 20)
running = True
target_x, target_y = 100, 100

surf = pygame.image.load("assets/obstacles/zombie_charger/bounding_box.png")
bounding = surf.get_bounding_rect()

surf_blit_x = target_x - bounding.x
surf_blit_y = target_y - bounding.y

bounding_on_screen = bounding.copy()
bounding_on_screen.topleft = (target_x, target_y)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("white")

    mouse_over = bounding_on_screen.collidepoint(pygame.mouse.get_pos())
    text = game_font.render(str(mouse_over), False, "black")
    screen.blit(text, (10,10))

    # Blit the full surface at the shifted position:
    screen.blit(surf, (surf_blit_x, surf_blit_y))

    pygame.display.flip()
    clock.tick(60)
pygame.quit()