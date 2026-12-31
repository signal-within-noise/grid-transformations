import numpy as np
from scipy import ndimage


def ninety_deg_rot(input_grid):
    output_grid = np.rot90(input_grid, k=1)
    return output_grid


def mirror_bottom_on_top(input_grid):
    input_1 = input_grid[input_grid.shape[0] // 2:, :]
    input_2 = np.flip(input_1, axis=0)
    output_grid = np.vstack((input_2, input_1))
    return output_grid


def recolor_hollow_outline(input_grid, outline_color, new_outline_color):
    output_grid = input_grid.copy()

    outline = input_grid == outline_color
    labels, n = ndimage.label(outline)

    for label in range(1, n + 1):
        obj = labels == label
        filled = ndimage.binary_fill_holes(obj)
        is_enclosed = (filled & ~obj).any()
        if is_enclosed:
            output_grid[obj] = new_outline_color

    return output_grid


def hollow_out_objects(input_grid):
    output_grid = input_grid.copy()

    for color in np.unique(input_grid):
        if color == 0:
            continue

        mask = input_grid == color
        labeled_grid, objects_found = ndimage.label(mask)

        for object_found in range(1, objects_found + 1):
            cells = np.argwhere(labeled_grid == object_found)
            rows = cells[:, 0]
            cols = cells[:, 1]

            min_row = rows.min()
            max_row = rows.max()
            min_col = cols.min()
            max_col = cols.max()

            output_grid[min_row + 1: max_row, min_col + 1: max_col] = 0

    return output_grid