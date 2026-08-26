for x in range(-2, 3):
    for y in range(5):
        if abs(x) == 2 and y not in (2, 3):
            pydle(2 + x, y, "", "white")
        elif abs(x) == 2 or y in (1, 4) and (x, y) != (0, 1):
            pydle(2 + x, y, "", "blue")
        elif y == 0:
            pydle(2 + x, y, "", "orange" if x == 0 else "brown")
        else:
            pydle(2 + x, y, "🖤" if x == 0 == y - 2 else "", "purple")
