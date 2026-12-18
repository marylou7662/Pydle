for i in range(25):
    pydle(i%5, i//5,
         "◽" if i in [1,3,5,9,11,13,15,17,19,21,23] else "",
         "white" if i in [0,4,6,7,8,16,18,22] else
         "brown")

# ⬜🟫🟫🟫⬜
# 🟫⬜⬜⬜🟫
# 🟫🟫🟫🟫🟫
# 🟫⬜🟫⬜🟫
# 🟫🟫⬜🟫🟫
