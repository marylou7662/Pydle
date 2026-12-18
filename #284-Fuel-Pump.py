for i in range(25):
    pydle(i%5,i//5, 
         "$" if i==6 else
         "50" if i==7 else
         "╲" if i==9 else
         "00" if i==11 else
         "10" if i==12 else
         "‖" if i in [14,19] else
         "U" if i==24 else "",
          "black" if i in [0,3,4] else
          "zinc" if i in [6,7,11,12] else
          "gray" if i in [9,14,19,24] else
          "red")

# ⬛🟥🟥⬛⬛
# 🟥⬜⬜🟥⬛
# 🟥⬜⬜🟥⬛
# 🟥🟥🟥🟥⬛
# 🟥🟥🟥🟥⬛
