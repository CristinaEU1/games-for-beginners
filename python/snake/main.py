# Your original playable game (keyboard control)

import pygame as pyg
from SnakeAssets import *
from rich import print

# Initialize Window
pyg.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
FPS = 10
print(f"Width: {SCREEN_WIDTH}, Height: {SCREEN_HEIGHT}")
screen = pyg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pyg.time.Clock()
running = True
snake = Snake()
walls = Walls()
food = Food()
food.drop_food()

score = 0

while running:
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            running = False
    
    KEY = pyg.key.get_pressed()
    if KEY[pyg.K_w]:
        snake.UP()
    elif KEY[pyg.K_s]:
        snake.DOWN()
    elif KEY[pyg.K_a]:
        snake.LEFT()
    elif KEY[pyg.K_d]:
        snake.RIGHT()
    
    screen.fill('black')

    #for growth of snake
    grow = False
    if snake.get_head().colliderect(food.get_food_head()):
        grow = True
        score += 1
        food.drop_food()
    snake.move_snake(grow)

    if walls.check_wall_collision(snake, screen_WIDTH=SCREEN_WIDTH, screen_HEIGHT=SCREEN_HEIGHT):
        running = False
        print("[red]GAME OVER![/red]")
        print(f"Score: [bold green]{score}[/bold green]")

    walls.draw_walls(screen, SCREEN_WIDTH, SCREEN_HEIGHT)
    snake.draw_snake(screen)
    food.draw_food(screen)
    pyg.display.flip()
    pyg.display.set_caption(f"PySnake - Score: {score}")

    clock.tick(FPS)

pyg.quit()
