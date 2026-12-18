for i in range(25):
    pydle(i%5, i//5,
         "." if i in [0,2,10,14,22,24] else
         "⟋" if i in [4,8,12,16,20] else "",
         "blue" if i in [6,7,8,11,12,13,16,17,18] else
         "black")

# ⬛⬛⬛⬛⬛
# ⬛🟦🟦🟦⬛
# ⬛🟦🟦🟦⬛
# ⬛🟦🟦🟦⬛
# ⬛⬛⬛⬛⬛
