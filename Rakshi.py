N=int(input("Enter the length of the fibonacci sequence(N):"))
print(f"\n fibonacci sequence of length{N}:")
a,b=0,1
for I in range(N): 
    print(a,end="#") 
    a,b=b,a+b
    
         

     