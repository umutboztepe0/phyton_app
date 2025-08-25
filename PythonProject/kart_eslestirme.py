import pygame
import random
import time

# ----------------- Ayarlar -----------------
pygame.init()
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 4, 4  # 4x4 kart
CARD_SIZE = WIDTH // COLS
FPS = 30
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (50, 200, 50)
RED = (200, 50, 50)

# ----------------- Ekran -----------------
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kart Eşleştirme Oyunu")
clock = pygame.time.Clock()

# ----------------- Kartlar -----------------
# 8 çift kart için semboller
symbols = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'] * 2
random.shuffle(symbols)

# Kart durumları
cards = [{'symbol': symbols[i], 'revealed': False, 'matched': False} for i in range(ROWS * COLS)]


# ----------------- Fonksiyonlar -----------------
def draw_board():
    screen.fill(WHITE)
    for row in range(ROWS):
        for col in range(COLS):
            idx = row * COLS + col
            card = cards[idx]
            x = col * CARD_SIZE
            y = row * CARD_SIZE
            rect = pygame.Rect(x, y, CARD_SIZE - 5, CARD_SIZE - 5)
            if card['revealed'] or card['matched']:
                pygame.draw.rect(screen, GREEN, rect)
                font = pygame.font.SysFont(None, 60)
                text = font.render(card['symbol'], True, BLACK)
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)
            else:
                pygame.draw.rect(screen, RED, rect)


def get_card_index(pos):
    x, y = pos
    col = x // CARD_SIZE
    row = y // CARD_SIZE
    return row * COLS + col


# ----------------- Oyun Döngüsü -----------------
first_card = None
second_card = None
running = True

while running:
    clock.tick(FPS)
    draw_board()
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            idx = get_card_index(pygame.mouse.get_pos())
            card = cards[idx]
            if not card['revealed'] and not card['matched']:
                card['revealed'] = True
                if first_card is None:
                    first_card = card
                elif second_card is None:
                    second_card = card
                    pygame.display.flip()
                    time.sleep(0.5)
                    if first_card['symbol'] == second_card['symbol']:
                        first_card['matched'] = True
                        second_card['matched'] = True
                    else:
                        first_card['revealed'] = False
                        second_card['revealed'] = False
                    first_card = None
                    second_card = None

pygame.quit()