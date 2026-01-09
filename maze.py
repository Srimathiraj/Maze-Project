import pygame
import sys

# Maze Data
maze = [
    ['S','0','1','0'],
    ['1','0','1','0'],
    ['0','0','0','G']
]

ROWS, COLS = len(maze), len(maze[0])
CELL = 100
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL + 80  # Extra space for moves panel

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("3D Glossy Maze")
font = pygame.font.SysFont("Arial", 32, bold=True)

# 3D Glossy Rectangle
def draw_3d_tile(x, y, color):
    rect = pygame.Rect(x, y, CELL, CELL)

    # Base tile
    pygame.draw.rect(screen, color, rect)

    # Glossy top highlight
    glossy = pygame.Rect(x, y, CELL, CELL//2)
    highlight = (min(color[0]+60,255), min(color[1]+60,255), min(color[2]+60,255))
    pygame.draw.rect(screen, highlight, glossy)

    # Bottom shadow
    shadow = pygame.Rect(x, y+CELL//2, CELL, CELL//2)
    dark = (max(color[0]-40,0), max(color[1]-40,0), max(color[2]-40,0))
    pygame.draw.rect(screen, dark, shadow)

    # Border
    pygame.draw.rect(screen, (0,0,0), rect, 3)

# Find Start/Goal
def find_pos(symbol):
    for i in range(ROWS):
        for j in range(COLS):
            if maze[i][j] == symbol:
                return i, j

def valid(x, y):
    return 0 <= x < ROWS and 0 <= y < COLS and maze[x][y] != '1'


start = find_pos('S')
goal = find_pos('G')

player_pos = list(start)
moves = 0

# Draw Maze
def draw_maze():
    for r in range(ROWS):
        for c in range(COLS):
            x = c * CELL
            y = r * CELL

            if maze[r][c] == '1':
                draw_3d_tile(x, y, (40, 40, 40))         # Wall
            elif maze[r][c] == '0':
                draw_3d_tile(x, y, (180, 180, 250))      # Path
            elif maze[r][c] == 'S':
                draw_3d_tile(x, y, (0, 200, 0))          # Start
            elif maze[r][c] == 'G':
                draw_3d_tile(x, y, (220, 30, 30))        # Goal

# Draw Player
def draw_player():
    x = player_pos[1] * CELL
    y = player_pos[0] * CELL
    draw_3d_tile(x, y, (30, 80, 255))  # Player in Glossy Blue

# Draw Moves Counter
def draw_moves():
    panel = pygame.Rect(0, ROWS*CELL, WIDTH, 80)
    pygame.draw.rect(screen, (230,230,230), panel)
    text = font.render(f"Moves: {moves}", True, (0,0,0))
    screen.blit(text, (20, ROWS*CELL + 20))

# Move Player
def move(dir):
    global moves
    x, y = player_pos

    if dir == "up":
        nx, ny = x-1, y
    elif dir == "down":
        nx, ny = x+1, y
    elif dir == "left":
        nx, ny = x, y-1
    elif dir == "right":
        nx, ny = x, y+1
    else:
        return

    if valid(nx, ny):
        player_pos[0], player_pos[1] = nx, ny
        moves += 1

# Check if finished
def is_finished():
    return tuple(player_pos) == goal

# GAME LOOP
running = True
while running:
    screen.fill((255,255,255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                move("up")
            elif event.key == pygame.K_DOWN:
                move("down")
            elif event.key == pygame.K_LEFT:
                move("left")
            elif event.key == pygame.K_RIGHT:
                move("right")

    draw_maze()
    draw_player()
    draw_moves()

    pygame.display.update()  # Update the display

    if is_finished():
        print("Maze Completed in", moves, "moves!")
        running = False

pygame.quit()
sys.exit()
