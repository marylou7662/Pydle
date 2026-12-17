for i in range(25):
    pydle(i%5, i//5, "",
         "pink" if i in [6,7,8,10,12,14,15,17,19,21,22,23] else
         "black" if i in [11,13,16,18] else
         "orange")

# 🟧🟧🟧🟧🟧
# 🟧🟥🟥🟥🟧
# 🟥⬛🟥⬛🟥
# 🟥⬛🟥⬛🟥
# 🟧🟥🟥🟥🟧
