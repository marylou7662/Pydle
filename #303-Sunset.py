for i in range(25):
    pydle(i%5,i//5,
         "⛵"*(i==17),
          "teal"*(i in [0,1,2,3,4,5,9,10,14]) or
         "orange"*(i in [6,7,8,11,13])or 
         "yellow"*(i==12) or 
         "blue")

# 🟦🟦🟦🟦🟦
# 🟦🟧🟧🟧🟦
# 🟦🟧🟨🟧🟦
# 🟦🟦🟦🟦🟦
# 🟦🟦🟦🟦🟦
