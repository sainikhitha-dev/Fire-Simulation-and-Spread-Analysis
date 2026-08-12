import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

EMPTY = 0
WALL = 1
FIRE = 2

grid = np.array([
    [1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,1,0,0,1],
    [1,0,1,1,1,0,1,0,0,1],
    [1,0,1,0,0,0,1,0,0,1],
    [1,0,1,0,1,0,0,0,0,1],
    [1,0,0,0,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,0,1],
    [1,0,0,1,1,0,0,1,0,1],
    [1,0,0,0,0,0,0,0,2,1],
    [1,1,1,1,1,1,1,1,1,1]
])

colors = {
    EMPTY: (1, 1, 1),
    WALL: (0.3, 0.3, 0.3),
    FIRE: (1, 0, 0)
}

def grid_to_rgb(grid):
    rgb = np.zeros((grid.shape[0], grid.shape[1], 3))

    for key, color in colors.items():
        rgb[grid == key] = color

    return rgb


def spread_fire(grid):
    new_grid = grid.copy()

    rows, cols = grid.shape

    for i in range(rows):
        for j in range(cols):

            if grid[i, j] == FIRE:

                directions = [
                    (-1, 0),
                    (1, 0),
                    (0, -1),
                    (0, 1)
                ]

                for di, dj in directions:

                    ni = i + di
                    nj = j + dj

                    if 0 <= ni < rows and 0 <= nj < cols:

                        if grid[ni, nj] == EMPTY:
                            new_grid[ni, nj] = FIRE

    return new_grid


fig, ax = plt.subplots()

im = ax.imshow(grid_to_rgb(grid))

ax.set_title("Fire Simulation - Step 0")
ax.set_xticks(range(10))
ax.set_yticks(range(10))
ax.grid(True)


def update(frame):
    global grid

    grid = spread_fire(grid)

    im.set_array(grid_to_rgb(grid))

    ax.set_title(f"Fire Simulation - Step {frame + 1}")

    return [im]


ani = animation.FuncAnimation(
    fig,
    update,
    frames=15,
    interval=800,
    repeat=False
)

plt.show()