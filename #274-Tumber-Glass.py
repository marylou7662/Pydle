for i in range(25):
    pydle(i%5, i//5,
        "🧊" if i in [6,7] else "",
        "yellow" if i in [6,7,8] else
        "orange" if i in [11,12,13] else
        "brown" if i in [16,17,18] else
        "gray" if i in [4,9,14,19,24] else
        "zinc")

# ⬜⬜⬜⬜⬛ 
# ⬜🟨🟨🟨⬛ 
# ⬜🟧🟧🟧⬛ 
# ⬜🟫🟫🟫⬛ 
# ⬜⬜⬜⬜⬛ 
