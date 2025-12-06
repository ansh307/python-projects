def pattern(N):
    #Ascending pattern
    for i in range(1, 2*N, 2): 
       print(" ".join(map(str, range(1, i + 1))))
    #Descending pattern
    for i in range(2*N-3, 0, -2):  
        print(" ".join(map(str, range(1, i + 1))))

N = int(input("Enter value of N: "))
pattern(N)
