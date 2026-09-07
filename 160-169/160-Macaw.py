for x in range(5):
    for y in range(5):
        if y > x + 1 or y > 4 - x and y < 3 or 5 * y + x in (2, 5, 24):
            pydle(x, y, "", "white")
        elif x == 1:
            pydle(x, y, "", "green" if y == 0 else "yellow")
        elif x > 1:
            pydle(x, y, "", "orange" if x == 2 == y - 1 else "blue")

# ⬛🟩⬜🟦🟦
# ⬜🟨🟦🟦⬜
# ⬜🟨🟦⬜⬜
# ⬜⬜🟧🟦🟦
# ⬜⬜⬜🟦⬜