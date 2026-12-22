for i in range(25):
    pydle(i%5,i//5,"",
         "red"*(i ==4)or
         "black"*(i in [3,9,20]) or
         "yellow"*(i in [7,8,11,12,13,16,17]) or
         "brown"*(i in [15,21]) or
         "white")

# ⬜⬜⬜⬛🟥
# ⬜⬜🟨🟨⬛
# ⬜🟨🟨🟨⬜ 
# 🟫🟨🟨⬜⬜
# ⬛🟫⬜⬜⬜
