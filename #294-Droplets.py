for i in range(25):
    pydle(i%5, i//5, "",
         "zinc" if i in [3,11,18] else
         "teal" if i in [5,7,22] else
         "blue" if i in [4,8,9,10,15,16,19,23,24] else
         "white")

# ⬜⬜⬜⬜🟦
# 🟦⬜🟦🟦🟦
# 🟦⬜⬜⬜⬜
# 🟦🟦⬜⬜🟦
# ⬜⬜🟦🟦🟦
