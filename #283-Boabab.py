for i in range(25):
    pydle(i%5, i//5,
        "*"*(i in [1,3,5,7,9]),
        "green"*(i in [0,2,4,6,8,10,14]) or
        "lime"*(i in [1,3,5,7,9]) or
        "0"*(i in [15,19]) or
        "brown")

# 🟩🟩🟩🟩🟩
# 🟩🟩🟩🟩🟩
# 🟩🟫🟫🟫🟩
# ⬛🟫🟫🟫⬛
# 🟫🟫🟫🟫🟫
