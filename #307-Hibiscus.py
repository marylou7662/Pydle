for i in range(25):
    pydle(i%5,i//5,
         "⠿"*(i==4)or
         "╱"*(i in [8,12]),
         "red"*(i==12)or 
         "yellow"*(i==4)or 
         "blue"*(i in [0,1,3,5,9])or 
         "green"*(i in [15,19,20,21,23,24])or
         "pink")

# 🟦🟦🟥🟦🟨
# 🟦🟥🟥🟥🟦
# 🟥🟥🟥🟥🟥
# 🟩🟥🟥🟥🟩
# 🟩🟩🟥🟩🟩
