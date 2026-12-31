import numpy as np

from transforms import (
    ninety_deg_rot,
    mirror_bottom_on_top,
    recolor_hollow_outline,
    hollow_out_objects,
)

from examples import examples


for i, example in enumerate(examples, start=1):
    input_grid = np.array(example)

    print("\n" + "=" * 50)
    print(f"EXAMPLE {i}")
    print("=" * 50)

    print("\nINPUT")
    print(input_grid)

    print("\n" + "-" * 30)
    print("90° ROTATION")
    print(ninety_deg_rot(input_grid))

    print("\n" + "-" * 30)
    print("BOTTOM → TOP MIRROR")
    print(mirror_bottom_on_top(input_grid))

    print("\n" + "-" * 30)
    print("RECOLOR HOLLOW OUTLINE")
    print(recolor_hollow_outline(input_grid, 2, 5))

    print("\n" + "-" * 30)
    print("HOLLOW OUT OBJECTS")
    print(hollow_out_objects(input_grid))
