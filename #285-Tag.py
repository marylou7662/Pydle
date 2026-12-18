for i in range(25):
    pydle(i%5, i//5, "",
         "yellow" if i==6 else
         "white" if i in [3,4,9,15,19,20,21,23,24] else
         "blue")

# 🟦🟦🟦⬜⬜
# 🟦🟨🟦🟦⬜
# 🟦🟦🟦🟦🟦
# ⬜🟦🟦🟦⬜
# ⬜⬜🟦⬜⬜
