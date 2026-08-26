for x in range(5):
    for y in range(5):
        c = "orange"
        b = ""
        if x%4<1 and y%4<1:
            c = "white"
        if x%4>0 and y%4>0:
            c = "yellow"
            if x==y:
                b = "🥬"
            if x%2>0 and y%2>0:
                b = "🫒"
            if x==2 and y in (1,3) or y==2 and x in (1,3):
                b = "🌶️"
        pydle(x, y, b, c)
