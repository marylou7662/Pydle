for i in range(25):
    pydle(i%5,i//5,"",
         "zinc"if i in[1,2,3] else
         "maroon" if i==7 else
         "orange" if i in [11, 13, 15, 19] else
         "gray" if i in [12, 16,17, 18, 20,21,22,23,24] else
         "white")

# ⬜⬜⬜⬜⬜ 
# ⬜⬜🟥⬜⬜ 
# ⬜🟧⬛🟧⬜ 
# 🟧⬛⬛⬛🟧 
# ⬛⬛⬛⬛⬛ 
