from itertools import product
T={0:(3,4,2,1,0),1:(1,3,0,2,4)}; re=[0,1,3,4,2]
bad=0;n=0
for L in range(1,17):
  for w in product((0,1),repeat=L):
    s=0
    for b in w: s=T[b][s]
    # wave amplitude z=sum b_k i^(L-1-k), exact Gaussian integers
    x=y=0
    for b in w: x,y=-y+b,x
    c=0
    for _ in w: c=(3*c+4)%5
    n+=1; bad+= re[s]!=(c+2*(x+3*y))%5
print("words",n,"mismatches",bad)
