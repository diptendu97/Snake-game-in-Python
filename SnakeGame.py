import tkinter as tk
import random
import time

class SnakeGame:
    def __init__(self, master):
        self.master = master
        self.master.title('Snake Game')
        self.canvas = tk.Canvas(self.master, width=400, height=400)
        self.canvas.pack()
        self.master.bind('<KeyPress>', self.change_direction)
        self.direction = 'Right'
        self.score = 0
        self.snake = [(200, 200), (190, 200), (180, 200)]
        self.food = self.create_food()
        self.speed = 100
        self.game_over = False
        self.update()

    def create_food(self):
        x = random.randint(0, 39) * 10
        y = random.randint(0, 39) * 10
        self.canvas.create_rectangle(x, y, x+10, y+10, fill='red')
        return x, y

    def change_direction(self, event):
        key = event.keysym
        if key == 'Up' and self.direction != 'Down':
            self.direction = 'Up'
        elif key == 'Down' and self.direction != 'Up':
            self.direction = 'Down'
        elif key == 'Left' and self.direction != 'Right':
            self.direction = 'Left'
        elif key == 'Right' and self.direction != 'Left':
            self.direction = 'Right'

    def move_snake(self):
        head = self.snake[0]
        if self.direction == 'Up':
            new_head = (head[0], head[1] - 10)
        elif self.direction == 'Down':
            new_head = (head[0], head[1] + 10)
        elif self.direction == 'Left':
            new_head = (head[0] - 10, head[1])
        else:
            new_head = (head[0] + 10, head[1])
        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1
            self.speed -= 1
            self.canvas.delete('food')
            self.food = self.create_food()
        else:
            self.canvas.delete(self.snake[-1])
            self.snake.pop()

    def check_collision(self):
        head = self.snake[0]
        if head[0] < 0 or head[0] >= 400 or head[1] < 0 or head[1] >= 400:
            self.game_over = True
        for segment in self.snake[1:]:
            if head == segment:
                self.game_over = True

    def update(self):
        if not self.game_over:
            self.move_snake()
            self.check_collision()
            if not self.game_over:
                self.canvas.delete('snake')
                for segment in self.snake:
                    self.canvas.create_rectangle(segment[0], segment[1], segment[0]+10, segment[1]+10, fill='green', tags='snake')
                self.master.after(self.speed, self.update)
            else:
                self.canvas.create_text(200, 200, text=f'Game Over! Score: {self.score}', fill='cyan', font=('Helvetica', 24))
        else:
            self.canvas.create_text(200, 200, text=f'Game Over! Score: {self.score}', fill='black', font=('Helvetica', 24))

if __name__ == "__main__":
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()
