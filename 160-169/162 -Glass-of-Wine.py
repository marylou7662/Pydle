for x in range(-1, 2):
    for y in range(5):
        if (abs(x), y) != (1, 3):
            pydle(2 + x, y, "", "red" if y in (1, 2) else "yellow")

# ⬛🟨🟨🟨⬛
# ⬛🟥🟥🟥⬛
# ⬛🟥🟥🟥⬛
# ⬛⬛🟨⬛⬛
# ⬛🟨🟨🟨⬛