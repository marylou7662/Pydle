r=range(5)
for x in r:
 for y in r:pydle(x,y,"","white")
for x,y in [(2,0)]:pydle(x,y,"","black")
for x,y in [(1,1),(2,1),(3,2),(3,3)]:pydle(x,y,"","yellow")
for x,y in [(3,0),(3,1),(4,2),(1,3),(4,3),(2,4),(3,4)]:pydle(x,y,"","green")

# ⬜⬜⬛🟩⬜
# ⬜🟨🟨🟩⬜
# ⬜⬜⬜🟨🟩
# ⬜🟩⬜🟨🟩
# ⬜⬜🟩🟩⬜