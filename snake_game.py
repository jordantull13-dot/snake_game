import pygame
pygame.init()
screen=pygame.display.set_mode((800,600))
pygame.display.set_caption("snake game")
game_on=True
x_position=200
y_position=200
while game_on:
    screen.fill("blue")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_on=False
    y_position-=1
    pygame.draw.rect(screen, "orange", (x_position,y_position,300,100))
    pygame.display.flip()