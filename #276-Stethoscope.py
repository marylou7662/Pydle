for i in range(25):
    pydle(
        i % 5, i // 5,
        ">" if i == 0 else
        "<" if i == 2 else
        "🫀" if i == 4 else
        "",
        "blue" if i in [0,2,5,7,9] else
        "purple" if i in [10,11,12,14,16,19,21,22,23] else
        "zinc")

# 🟦⬜🟦⬜⬜
# 🟦⬜🟦⬜🟦
# 🟪🟪🟪⬜🟪
# ⬜🟪⬜⬜🟪
# ⬜🟪🟪🟪⬜
