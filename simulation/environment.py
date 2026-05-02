import random
import pygame
import numpy
import matplotlib
import cv2

class GridEnvironment:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols

        self.grid = [[0 for _ in range(cols)] for _ in range(rows)]

        self.generate_obstacles()

    def generate_obstacles(self):
        obstacle_count = 60

        for _ in range(obstacle_count):
            x = random.randint(0, self.rows - 1)
            y = random.randint(0, self.cols - 1)

            if (x, y) not in [(0, 0), (19, 19)]:
                self.grid[x][y] = 1