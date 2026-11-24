import numpy as np
mat=[[1, -1, 1],[-1, 0, 1],[1, -1, 1]]
rowCount=set()
colCount=set()
matrix=np.array(mat)
m,n=matrix.shape
print(n,m)
print(mat)
for i in range(m):
    print(mat[i])
for i in range(m):
    for j in range(n):
        if mat[i][j]==0:
            rowCount.add(i)
            colCount.add(j)
print("Row Count is ",rowCount)
print("Col Count is ",colCount)

for i in range(m):
    for j in range(n):
        if i in rowCount or j in colCount:
            mat[i][j]=0

for i in range(m):
    print(mat[i])


        

        
            
            
