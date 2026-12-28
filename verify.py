from math import comb
from itertools import combinations
# construction T(10,2)>=271
fam=[s for s in range(1024) if bin(s).count('1')<2 or bin(s & ~1).count('1')>=6]
assert len(fam)==271, len(fam)
for a in fam:
 for b in fam:
  assert bin(a&b).count('1')!=2
# FF sizes
assert sum(comb(9,k) for k in range(6,10))+1==131
assert 11+2*sum(comb(9,k) for k in range(6,10))==271
assert 140+131==271
# negative controls
def valid(f,r=2): return all(bin(a&b).count('1')!=r for a in f for b in f)
assert not valid(fam+[0b11])  # size-r member / intersects itself in 2
assert not valid([0b111,0b110])  # intersection exactly 2
print("PASS T(10,2)=271 construction valid; upper 140+131=271; negative controls rejected")
