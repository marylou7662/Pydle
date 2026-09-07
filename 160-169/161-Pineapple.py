for x in range(5):
    for y in range(5):
        if x * y == 0 and x + y < 2:
            pydle(x, y, "", "green")
        elif x * y in (0, 4) and x - y != 0:
            pydle(x, y, "", "white")
        else:
            pydle(x, y, "", "orange" if x < [0, 2, 4, 5][y - 1] else "yellow")

# 🟩🟩⬜⬜⬜
# 🟩🟨🟨🟨⬜
# ⬜🟧🟨🟨🟨
# ⬜🟧🟧🟧🟨
# ⬜⬜🟧🟧🟧