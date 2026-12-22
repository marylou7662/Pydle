for i in range(25):
    pydle(i%5,i//5,"",
         "white"*(i in [1,2,3,7,20,24])or 
         "yellow"*(i in [0,5,6,10,11,15,16,21])or 
         "lime"*(i in [12,17,22])or 
         "green")

# 🟨⬜⬜⬜🟩
# 🟨🟨⬜🟩🟩
# 🟨🟨🟩🟩🟩
# 🟨🟨🟩🟩🟩
# ⬜🟨🟩🟩⬜
