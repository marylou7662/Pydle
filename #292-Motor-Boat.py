for i in range(25):
    pydle(i%5,i//5, "",
         "white" if i in [0,2,3,10] else
         "teal" if i==1 else
         "gray" if i==4 else
         "orange" if i in [5,6,7,8,11,12,13] else
         "zinc" if i in [9,14] else
         "blue")

# ⬜🟦⬜⬜⬛
# 🟧🟧🟧🟧⬜
# ⬜🟧🟧🟧⬜
# 🟦🟦🟦🟦🟦
# 🟦🟦🟦🟦🟦
