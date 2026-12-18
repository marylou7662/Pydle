for i in range(25):
    pydle(i%5, i//5, "",
         "gray" if i in [1,3,5,9,10,14,15,19,21,23] else
         "blue" if i in [2,12,17,22] else
         "white")

# ⬜⬛🟦⬛⬜
# ⬛⬜⬜⬜⬛
# ⬛⬜🟦⬜⬛
# ⬛⬜🟦⬜⬛
# ⬜⬛🟦⬛⬜
