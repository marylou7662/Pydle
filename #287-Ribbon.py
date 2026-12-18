for i in range(25):
    pydle(i%5, i//5, "",
         "maroon" if i in [1,2,3,6,8,12,16,20] else
         "red" if i in [18,24] else
         "white")

# ⬜🟥🟥🟥⬜
# ⬜🟥⬜🟥⬜
# ⬜⬜🟥⬜⬜
# ⬜🟥⬜🟥⬜
# 🟥⬜⬜⬜🟥
