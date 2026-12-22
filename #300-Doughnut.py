for i in range(25):
    pydle(i%5, i//5, "",
         "white"*(i in [0,4,12,20,24]) or
         "yellow"*(i in [15,19,21,22,23]) or
         "brown")

# ⬜🟫🟫🟫⬜
# 🟫🟫🟫🟫🟫
# 🟫🟫⬜🟫🟫
# 🟨🟫🟫🟫🟨
# ⬜🟨🟨🟨⬜
