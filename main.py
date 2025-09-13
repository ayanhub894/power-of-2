def power_2(N): 
    if N == 0: 
        return 0 
    if (N & (~(N - 1))) == N: 
        return 1 
    
N = int(input("Enter a number: ")) 
if power_2(N): 
    print(f"{N} is a power of 2") 
else:
    print(f"{N} is not a power of 2")