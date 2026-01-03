import pygame
import sys
import ctypes
import random
import numpy as np
import cv2
import algorithms


sort_functions = (
    # algorithms.selectionsort,
    # algorithms.bubblesort,
    algorithms.quicksort,
    algorithms.shellsort,
    algorithms.mergesort,
    algorithms.heapsort,
    algorithms.binaryinsertionsort,
)

WIDTH, HEIGHT = 1680, 1050
SANPLE = 1024
IMG_W = 1024
COLUMN = IMG_W // SANPLE

ctypes.windll.user32.SetProcessDPIAware()
pygame.init()
pygame.display.set_caption("Regulus Mother Sorting")
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)

img = cv2.imread("regulus.png")
dsize = (IMG_W, int(img.shape[0] / img.shape[1] * IMG_W))
img = cv2.resize(img, dsize)
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

surfs = []
for i in range(SANPLE):
    part = img[:, i * COLUMN:(i + 1) * COLUMN, :]
    IMG_H = part.shape[0]
    surfs.append(pygame.image.frombuffer(part.tobytes(), (COLUMN, IMG_H), "RGB"))


pygame.mixer.music.load("SoYouHaveaMather.ogg", )
sound_duration = pygame.mixer.Sound("SoYouHaveaMather.ogg").get_length()
pygame.mixer.music.play(-1)

nums = list(range(SANPLE))
random.shuffle(nums)

page = 2
sorting = sort_functions[page](nums)

font = pygame.font.SysFont("courier", 18)

img_surf = pygame.surface.Surface((IMG_W, IMG_H))
index_surf = pygame.surface.Surface((IMG_W, 50), pygame.SRCALPHA)
auxiliary_surf = pygame.surface.Surface((IMG_W, 20), pygame.SRCALPHA)
info_surf = pygame.surface.Surface((256, 256), pygame.SRCALPHA)
clock = pygame.time.Clock()
running = True 
while running:
    try:
        arr, temp, flag, field, swap, auxiliary = next(sorting)
    except StopIteration:
            random.shuffle(nums)
            page = (page + 1) % len(sort_functions)
            sorting = sort_functions[page](nums)
            pygame.time.wait(1000)
            continue

    screen.fill((0, 0, 0))
    index_surf.fill((0, 0, 0, 0))
    auxiliary_surf.fill((0, 0, 0, 0))
    info_surf.fill((0, 0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for index in range(len(arr)):
        img_surf.blit(surfs[arr[index]], (index * COLUMN, 0))
        rect = pygame.Rect(index * COLUMN, 0, 1, arr[index] * 50 // SANPLE)
        pygame.draw.rect(index_surf, (255, 255, 255), rect)

        color = None
        if index in field:
            color = (176, 243, 228)
        elif index in flag:
            if swap:
                color = (243, 228, 176)
            else:
                color = (228, 176, 243)
        
        if color:
            rect = pygame.Rect(index * COLUMN, 0, 1, IMG_H)
            pygame.draw.rect(img_surf, color, rect)

    for index in range(len(temp)):
        rect = pygame.Rect(index * COLUMN, 0, 1, temp[index] * 20 // SANPLE)
        rect.bottom = 20
        pygame.draw.rect(auxiliary_surf, (243, 228, 176), rect)

    text = font.render(f"fps: {clock.get_fps():.2f}", False, (255, 255, 255))
    info_surf.blit(text, (0, 0))
    text = font.render(f"sample: {SANPLE}", False, (255, 255, 255))
    info_surf.blit(text, (0, 20))
    text = font.render(f"page: {page}", False, (255, 255, 255))
    info_surf.blit(text, (0, 40))
    text = font.render(f"index: {flag[0]}", False, (255, 255, 255))
    info_surf.blit(text, (0, 60))
    
    screen.blit(img_surf, ((WIDTH - IMG_W) // 2, (HEIGHT - IMG_H) // 2))
    screen.blit(index_surf, ((WIDTH - IMG_W) // 2, (HEIGHT - IMG_H) // 2))
    screen.blit(auxiliary_surf, ((WIDTH - IMG_W) // 2, (HEIGHT - IMG_H) // 2 - 25))
    screen.blit(info_surf, ((WIDTH + IMG_W) // 2 + 10, (HEIGHT - IMG_H) // 2))
    if len(temp) > 0:
        text = font.render("AUXILIARY_SPACE", False, (255, 0, 0))
        screen.blit(text, ((WIDTH - IMG_W) // 2 + len(temp) * COLUMN + 10, (HEIGHT - IMG_H) // 2 - 25))
    pygame.display.flip()

    print(flag[0], end='    \r')
    try:
        pygame.mixer.music.set_pos(sound_duration * arr[flag[0]] / SANPLE)
    except (pygame.error, IndexError):
        pass

    clock.tick(SANPLE)


pygame.quit()
sys.exit()