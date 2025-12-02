import config
import random
import pygame
import sys


def set_up_field():
    mines = generate_mines()
    for i in range(config.SIDE_LENGTH_SQUARES):
        for j in range(config.SIDE_LENGTH_SQUARES):
            config.FIELD[i][j] = 0
            if (i, j) in mines:
                config.FIELD[i][j] = -1
    config.FIELD = generate_neighbors(config.FIELD)
    return mines


def generate_mines():
    mines = []
    for i in range(config.MINES):
        j = True
        while j:
            x = random.randint(0, config.SIDE_LENGTH_SQUARES - 1)
            y = random.randint(0, config.SIDE_LENGTH_SQUARES - 1)
            j = check_mines((x, y), mines)
            if not j:
                mines.append((x, y))


    return mines


def check_mines(position, mines):
    if position not in mines:
        return False
    return True


def generate_neighbors(field):
    for i in range(config.WINDOW_SIZE // config.CELL_SIZE):
        for j in range(config.WINDOW_SIZE // config.CELL_SIZE):
            if field[i][j] != -1:
                for x in range(-1, 2):
                    for y in range(-1, 2):
                        if 0 <= i + x < config.SIDE_LENGTH_SQUARES and 0 <= j + y < config.SIDE_LENGTH_SQUARES:
                            if field[i + x][j + y] == -1:
                                field[i][j] += 1
    return field



def check_win(): 
    got = 0 
    no = 0
    for x in range(config.SIDE_LENGTH_SQUARES): 
        for y in range(config.SIDE_LENGTH_SQUARES): 
            if config.FIELD[x][y] == -1 and config.SHOWN[x][y] == "FLAG": 
                got += 1 
            if config.SHOWN[x][y] == False or config.SHOWN[x][y] == "FLAG": 
                no += 1 
    if got == config.MINES or no == config.MINES: 
        print("You Win!") 
        pygame.quit() 
        sys.exit() 




def detect_click():
    ev = pygame.event.get()
    click = ""
    for event in ev:
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()


            click = ""


            if event.button == 1:
                click = "left"
            elif event.button == 3:
                click = "right" 
            return(pos[0] // config.CELL_SIZE, pos[1] // config.CELL_SIZE, click)
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    else:
        return(-1, -1, "")


def spread_blank(x, y, blanksarr):
    blanks = blanksarr


    if (config.FIELD[x][y] == -1 or config.SHOWN[x][y] == "FLAG"):
        return blanks
    elif (config.FIELD[x][y] != 0):
        blanks.append((x, y))
        return blanks


    if ((x, y) in blanks):
        return blanks


    blanks.append((x, y))


    i = config.SIDE_LENGTH_SQUARES - 1




    '''if 0 < x < config.SIDE_LENGTH_SQUARES -1 and 0 < y < config.SIDE_LENGTH_SQUARES -1:
        neighbors = [[x - 1, y], [x + 1, y], [x, y + 1], [x, y - 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif x == 0 and 0 < y < config.SIDE_LENGTH_SQUARES - 1:
        neighbors = [[x + 1, y], [x, y + 1], [x, y - 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif x == config.SIDE_LENGTH_SQUARES - 1 and 0 < y < config.SIDE_LENGTH_SQUARES - 1:
        neighbors = [[x - 1, y], [x, y + 1], [x, y - 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif y == 0 and 0 < x < config.SIDE_LENGTH_SQUARES - 1:
        neighbors = [[x - 1, y], [x + 1, y], [x, y + 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif y == config.SIDE_LENGTH_SQUARES - 1 and 0 < x < config.SIDE_LENGTH_SQUARES - 1:
        neighbors = [[x - 1, y], [x + 1, y], [x, y - 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif x == 0 and y == 1:
        neighbors = [[x + 1, y], [x, y + 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif x == 0 and y == config.SIDE_LENGTH_SQUARES - 1:
        neighbors = [[x + 1, y], [x, y - 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif x == config.SIDE_LENGTH_SQUARES - 1 and y == 0:
        neighbors = [[x - 1, y], [x, y + 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks)
    elif x == config.SIDE_LENGTH_SQUARES - 1 and y == config.SIDE_LENGTH_SQUARES - 1:
        neighbors = [[x - 1, y], [x, y - 1]]
        for neighbor in neighbors:
            blanks = spread_blank(neighbor[0], neighbor[1], blanks) '''
    if 0 < x < i and 0 < y < i:
        neighbors = [
            [x - 1, y], [x + 1, y], [x, y + 1], [x, y - 1],
            [x - 1, y - 1], [x - 1, y + 1], [x + 1, y - 1], [x + 1, y + 1]
        ]
    elif x == 0 and 0 < y < i:
        neighbors = [
            [x + 1, y], [x, y + 1], [x, y - 1],
            [x + 1, y - 1], [x + 1, y + 1]
        ]
    elif x == i and 0 < y < i:
        neighbors = [
            [x - 1, y], [x, y + 1], [x, y - 1],
            [x - 1, y - 1], [x - 1, y + 1]
        ]
    elif y == 0 and 0 < x < i:
        neighbors = [
            [x - 1, y], [x + 1, y], [x, y + 1],
            [x - 1, y + 1], [x + 1, y + 1]
        ]
    elif y == i and 0 < x < i:
        neighbors = [
            [x - 1, y], [x + 1, y], [x, y - 1],
            [x - 1, y - 1], [x + 1, y - 1]
        ]
    elif x == 0 and y == 0:
        neighbors = [
            [x + 1, y], [x, y + 1], [x + 1, y + 1]
        ]
    elif x == 0 and y == i:
        neighbors = [
            [x + 1, y], [x, y - 1], [x + 1, y - 1]
        ]
    elif x == i and y == 0:
        neighbors = [
            [x - 1, y], [x, y + 1], [x - 1, y + 1]
        ]
    elif x == i and y == i:
        neighbors = [
            [x - 1, y], [x, y - 1], [x - 1, y - 1]
        ]
    else:
        neighbors = []
   
    for neighbor in neighbors:
        blanks = spread_blank(neighbor[0], neighbor[1], blanks)
   
    return blanks






def draw_grid(screen):
    cellSize = config.CELL_SIZE
    font = pygame.font.SysFont(None, 24)


    for x in range (0, config.SIDE_LENGTH_SQUARES):
        for y in range(0, config.SIDE_LENGTH_SQUARES):
            square = config.FIELD[x][y]
            shown = config.SHOWN[x][y]


            rectfill = pygame.Rect(x * config.CELL_SIZE, y * config.CELL_SIZE, config.CELL_SIZE * 0.9, config.CELL_SIZE * 0.9)
            #rectout = pygame.Rect(x * config.CELL_SIZE, y * config.CELL_SIZE, config.CELL_SIZE * 0.1, config.CELL_SIZE * 0.1)
            color = config.GREEN
            if square == -1 and False: 
                color = config.BLUE
            if shown:
                color = config.BLACK 
            if shown == "FLAG": 
                color = config.RED 


            pygame.draw.rect(screen, color, rectfill)
            #pygame.draw.rect(screen, config.BLACK, rectout, 1)
            if shown and square != -1 and square != 0 and shown != "FLAG":
                text_surface = font.render(str(square), True, config.WHITE)  # black text
                text_rect = text_surface.get_rect(center=rectfill.center)


                screen.blit(text_surface, text_rect)


    pygame.display.update()


def gameTick(screen):
    clickx, clicky, clicktype = detect_click()
    if clickx == -1 and clicky == -1:
        pass #no click detected 
    if clicktype == "left":
        if all(all(cell == False for cell in row) for row in config.SHOWN): 
            if config.FIELD[clickx][clicky] != 0:
                mines = set_up_field()
                while config.FIELD[clickx][clicky] != 0:
                    mines = set_up_field()
                draw_grid(screen) 
        


        if config.FIELD[clickx][clicky] != 0:
            if config.SHOWN[clickx][clicky] == "FLAG": 
                pass 
            elif config.SHOWN[clickx][clicky] == True: 
                surround = 0 
                for x in range(-1, 2): 
                    for y in range(-1, 2): 
                        if 0 <= clickx + x < config.SIDE_LENGTH_SQUARES and 0 <= clicky + y < config.SIDE_LENGTH_SQUARES: 
                            if config.SHOWN[clickx + x][clicky + y] == "FLAG" and config.FIELD[clickx + x][clicky + y] == -1: 
                                surround += 1 
                if surround == config.FIELD[clickx][clicky]: 
                    for x in range(-1, 2): 
                        for y in range(-1, 2): 
                            if 0 <= clickx + x < config.SIDE_LENGTH_SQUARES and 0 <= clicky + y < config.SIDE_LENGTH_SQUARES: 
                                if config.SHOWN[clickx + x][clicky + y] != "FLAG": 
                                    config.SHOWN[clickx + x][clicky + y] = True 
                                if config.FIELD[clickx + x][clicky + y] == 0: 
                                    blanks = spread_blank(clickx + x, clicky + y, []) 
                                    for blank in blanks: 
                                        config.SHOWN[blank[0]][blank[1]] = True 
                



            else: 
                config.SHOWN[clickx][clicky] = True
        else:
            blanks = spread_blank(clickx, clicky, [])
            for blank in blanks:
                config.SHOWN[blank[0]][blank[1]] = True 
    elif clicktype == "right": 
        if not config.SHOWN[clickx][clicky]: 
            config.SHOWN[clickx][clicky] = "FLAG" 
        elif config.SHOWN[clickx][clicky] == "FLAG": 
            config.SHOWN[clickx][clicky] = False 

    if config.FIELD[clickx][clicky] == -1 and config.SHOWN[clickx][clicky] == True: 
        score = 0 
        for x in range(config.SIDE_LENGTH_SQUARES): 
            for y in range(config.SIDE_LENGTH_SQUARES): 
                if config.SHOWN[x][y] == "FLAG" and config.FIELD[x][y] == -1: 
                    score += 1 
        
        print(score)
        print("Game Over") 
        pygame.quit() 
        sys.exit() 
    
    


    draw_grid(screen) 

    check_win() 

