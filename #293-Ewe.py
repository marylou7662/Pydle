for i in range(25):
    pydle(i%5, i//5,
         "=" if i in [1,2,3,10,14,15,19,20,21,22,23,24] else "",
         "gray" if i in [0,4] else
         "orange" if i in [5,9] else
         "black" if i in [11,13] else
         "zinc" if i in [6,7,8,12,16,17,18] else
         "white")

# ⬛⬜⬜⬜⬛
# 🟧⬜⬜⬜🟧
# ⬜⬛⬜⬛⬜
# ⬜⬜⬜⬜⬜
# ⬜⬜⬜⬜⬜
