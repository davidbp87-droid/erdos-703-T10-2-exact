# second implementation: explicit element sets, brute pairs via set intersection
fam=[]
for mask in range(1024):
 A={i for i in range(10) if mask>>i & 1}
 if len(A)<2 or len(A-{0})>=6: fam.append(A)
assert len(fam)==271
assert all(len(A&B)!=2 for A in fam for B in fam)
# partition bound arithmetic from cited exact inputs T(9,2)=140, T(9,1)=131
assert 140+131==271
print("PASS verify2 set-based construction 271, all pair intersections !=2")
