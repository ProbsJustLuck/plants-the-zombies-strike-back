import pygame
import assets

def display_score(screen, start_time):
    time = pygame.time.get_ticks() - start_time

    score_surf = pygame.transform.scale_by(assets.game_font.render("SCORE: " + str(time // 100), False, "Black"), 1.5)
    score_rect = score_surf.get_rect(center=(400, 50))

    screen.blit(score_surf, score_rect)
    return time

def display_end_screen(screen):
    pass