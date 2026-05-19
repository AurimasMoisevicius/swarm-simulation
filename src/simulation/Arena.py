import random
from Config import GRID_SIZE, BLACK_RATIO

def generate_grid():
    total = GRID_SIZE * GRID_SIZE
    black_count = int(total * BLACK_RATIO)
    white_count = total - black_count

    cells = [1] * black_count + [0] * white_count
    random.shuffle(cells)

    grid = []
    for i in range(GRID_SIZE):
        row = cells[i * GRID_SIZE:(i + 1) * GRID_SIZE]
        grid.append(row)

    return grid