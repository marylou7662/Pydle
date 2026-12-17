for i in range(25):
    pydle(i%5, i//5, "",
         "white" if i in [0,3,4] else
         "gray" if i in [1,2,5,6,7,8,9] else
         "teal" if i in [12,13,17,18] else
         "black")

# ⬜⬛⬛⬜⬜
# ⬛⬛⬛⬛⬛
# ⬛⬛🟦🟦⬛
# ⬛⬛🟦🟦⬛
# ⬛⬛⬛⬛⬛
