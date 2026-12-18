for i in range(25):
    pydle(i%5, i//5,
         "|"*(i in [6,8]) or
         "^^"*(i==7),
         "red"*(i in [0,1,2,3,4,5,9]) or
         "zinc"*(i in [6,8]) or
         "yellow"*(i==7) or
         "orange"*(i in [11,12,13,17,21,23]) or
         "white")

# 🟥🟥🟥🟥🟥
# 🟥⬜🟨⬜🟥
# ⬜🟧🟧🟧⬜
# ⬜⬜🟧⬜⬜
# ⬜🟧⬜🟧⬜
