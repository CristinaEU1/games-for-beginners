import pygame as pyg
import random as ron

class Snake:
    def __init__(self):
        self.RED = (255, 0, 0)
        self.YELLOW = (255, 255, 0)
        # self.PURPLE = (102, 0, 204)
        self.BODY = [(25, 25)]
        self.DIRECTION = (0, 0)

    def draw_snake(self, screen):
        for block in self.BODY:
            pyg.draw.rect(screen, self.YELLOW, (*block, 25, 25))

    def move_snake(self, grow=False):
        pos_x, pos_y = self.BODY[0]
        dx, dy = self.DIRECTION
        new_head = (pos_x+dx, pos_y+dy)

        self.BODY.insert(0, new_head)
        if not grow:
            self.BODY.pop() # At zero condition, this will cost death
    
    def get_head(self):
        x, y = self.BODY[0]
        return pyg.Rect(x, y, 25, 25)
    
    def UP(self):
        self.DIRECTION = (0, -25)

    def DOWN(self):
        self.DIRECTION = (0, 25)

    def LEFT(self):
        self.DIRECTION = (-25, 0)

    def RIGHT(self):
        self.DIRECTION = (25, 0)
    
class Walls:
    def __init__(self):
        self.WHITE = (102, 115, 153)

    def draw_walls(self, screen, screen_WIDTH, screen_HEIGHT):
       for x in range(0, screen_WIDTH, 25):
           pyg.draw.rect(screen, self.WHITE, (x, 0, 25, 25))  # top
           pyg.draw.rect(screen, self.WHITE, (x, screen_HEIGHT-25, 25, 25)) # bottom
       for y in range(0, screen_HEIGHT, 25):
           pyg.draw.rect(screen, self.WHITE, (0, y, 25, 25)) # left
           pyg.draw.rect(screen, self.WHITE, (screen_WIDTH-25, y, 25, 25))
    
    def check_wall_collision(self, snake, screen_WIDTH, screen_HEIGHT):
        head = snake.get_head()
        return (
            head.left < 25 or
            head.right > screen_WIDTH - 25 or
            head.top < 25 or
            head.bottom > screen_HEIGHT - 25
        )

class Food:
    def __init__(self):
        self.RED = (255, 5, 0)
        self.pos = (100, 100)

    def drop_food(self):
        x = ron.randrange(1, (960 // 25) - 1) * 25
        y = ron.randrange(1, (500 // 25) - 1) * 25
        self.pos = (x, y)
        
    def draw_food(self, screen):
        pyg.draw.rect(screen, self.RED, (*self.pos, 25, 25))

    def get_food_head(self):
        return pyg.Rect(*self.pos, 25, 25)