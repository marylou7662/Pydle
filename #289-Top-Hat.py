for i in range(25):
    pydle(i%5, i//5, "",
         "yellow" if i in [11,12,13] else
         "white" if i in [0,4,5,9,10,14,15,19] else
         "gray" if i in [1,6,16,20] else
         "black")

# ⬜⬛⬛⬛⬜
# ⬜⬛⬛⬛⬜
# ⬜🟨🟨🟨⬜
# ⬜⬛⬛⬛⬜
# ⬛⬛⬛⬛⬛
