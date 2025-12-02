import config
import pygame
import environment


def main(): 
    pygame.init()
    screen = pygame.display.set_mode((config.WINDOW_SIZE, config.WINDOW_SIZE))
    clock = pygame.time.Clock()
    screen.fill(config.BLACK)
    pygame.display.set_caption("MineSweeper")


    mines = environment.set_up_field() 


    environment.draw_grid(screen)

    #game loop
    while True:
        environment.gameTick(screen)
        


main()

