for i in range(25):
    pydle(i%5, i//5,
         "╲" if i==24 else "",
         "black" if i in [0,4,20] else
         "white" if i in [6,7,8,11,13,16,17,18] else
         "yellow" if i==12 else
         "brown" if i==24 else
         "gray")

# ⬛⬛⬛⬛⬛
# ⬛⬜⬜⬜⬛
# ⬛⬜🟨⬜⬛
# ⬛⬜⬜⬜⬛
# ⬛⬛⬛⬛🟫
