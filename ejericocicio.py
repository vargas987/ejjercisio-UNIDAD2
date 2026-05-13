A=[[1,1,1],[2,-1,1],[1,2,-1]]
b=[12,7,6]
n=len(A)
for i in range(n):
    A[i].append(b[i])

for i in range(n):
    pivot=A[i][i]
    for j in range(i,n+1):
        A[i][j]=A[i][j]/pivot
        
    for k in range(i+1,n):
        fact=A[k][i]
        for r in range(i,n+1):
            A[k][r]=A[k][r]-fact*A[i][r]
    
    print(A)
    
    x=[0]*n
    for i in range(n-1,-1,-1):
        x[i]=A[i][n]
        for k in range(i+1,n):
            x[i]=x[i]-A[i][k]*x[k]
    
    print(x)