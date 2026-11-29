"""Exact checks of the three printed Gokai marking diagrams (scanpage307)."""
import json
MARKS={
6:([ [2,3],[0,5],[1,4],[],[],[] ],[[4],[3],[5],[1,4,5],[0,3,5],[2,3,4]]),
10:([[3,4,5,6],[0,4,5,9],[0,1,8,9],[1,2,7,8],[2,3,6,7],[],[2,7],[1,8],[0,9],[3,4,5,6]],[[7],[6],[5],[5],[8],[2,3,6,7,8],[1,5,8],[0,5,9],[4,5,6],[7]]),
14:([[4,5,6,7,8,9],[0,5,6,7,8,13],[0,1,6,7,12,13],[0,1,2,11,12,13],[1,2,3,10,11,12],[2,3,4,9,10,11],[3,4,5,8,9,10],[],[3,4],[2,3],[1,2],[0,1],[0,5,6,7,8],[4,5,6,7,8,9]],[[10],[9],[8],[7],[7],[7],[11],[3,4,5,8,9,10,11],[2,7,11],[1,7,12],[0,7,13],[6,7,8],[9],[10]])}
def line_sums(m):
 n=len(m)
 return [sum(r) for r in m]+[sum(c) for c in zip(*m)]+[sum(m[i][i] for i in range(n)),sum(m[i][n-1-i] for i in range(n))]
def construct(n,stars,circles):
 m=[]
 for r in range(n):
  row=[]
  for c in range(n):
   a=r+1+n*c;v=n-r+n*c
   assert not(c in stars[r] and c in circles[r])
   if r==c or r+c==n-1:
    assert c not in stars[r]+circles[r]
    x=a
   elif c in circles[r]:x=n*n+1-a
   elif c in stars[r]:x=v
   else:x=n*n+1-v
   row.append(x)
  m.append(row)
 return m
if __name__=='__main__':
 for n,(stars,circles) in MARKS.items():
  m=construct(n,stars,circles)
  sums=line_sums(m)
  print(json.dumps({'n':n,'unique':sorted(sum(m,[]))==list(range(1,n*n+1)),'sums':sums,'matrix':m}))
  if n!=14:
   assert sorted(sum(m,[]))==list(range(1,n*n+1))
   assert set(sums)=={n*(n*n+1)//2}
  else:
   added={8:[9,10],9:[10,11],10:[11,12],11:[12,13],12:[13]}
   refined=[row+added.get(r,[]) for r,row in enumerate(stars)]
   fixed=construct(n,refined,circles)
   assert sorted(sum(fixed,[]))==list(range(1,n*n+1))
   assert set(line_sums(fixed))=={1379}
   print(json.dumps({'refinement_14': 'nine missing asterisks restored for check only; original figure retained', 'added_zero_based':added,'all_lines':1379}))
 for n in range(4,65,4):
  m=[[r+1+n*c if (r%4==c%4 or r%4+c%4==3) else n*n-r-n*c for c in range(n)] for r in range(n)]
  assert set(line_sums(m))=={n*(n*n+1)//2}
 print('Doubly even orders4..64 all verified.')
