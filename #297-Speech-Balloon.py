for i in range(25):
    pydle(i%5, i//5, 
         "●" if i in [6,7,8] else "",
         "gray" if i in [15, 17,18,19,21,22,23,24] else
         "white")

# ⬜⬜⬜⬜⬜
# ⬜⬜⬜⬜⬜
# ⬜⬜⬜⬜⬜
# ⬛⬜⬛⬛⬛
# ⬜⬛⬛⬛⬛
