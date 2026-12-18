for i in range(25):
    pydle(i%5, i//5, "",
         "navy" if i in [2,4,6,8] else
         "blue" if i in [16,18,20,22] else
         "white")

# ⬜⬜🟦⬜🟦
# ⬜🟦⬜🟦⬜
# ⬜⬜⬜⬜⬜
# ⬜🟦⬜🟦⬜
# 🟦⬜🟦⬜⬜
