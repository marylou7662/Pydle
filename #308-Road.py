for i in range(25):
    pydle(i%5,i//5,"",
         "yellow"*(i==3)or 
         "green"*(i in [10,14])or 
         "zinc"*(i in [11,13,15,19])or 
         "blue"*(i in [0,1,2,4,5,6,7,8,9])or 
         "gray")

# 🟦🟦🟦🟨🟦
# 🟦🟦🟦🟦🟦
# 🟩⬜⬛⬜🟩
# ⬜⬛⬛⬛⬜
# ⬛⬛⬛⬛⬛
