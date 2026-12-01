# HackerRank: Loops
# https://www.hackerrank.com/challenges/python-loops/problem

if __name__ == '__main__':
    # n = int(input())
    ##for i in range(0,n):
      ##  print(i*i)
    # i = 0
    # while i < n:
    #     print(i * i)
    #     i += 1
    # for i in range(20,10,-2):
    #     print(i)
    # for i in range(1,5):
    #     for j in range(1,i):
    #         print("*",end=" ")
    #     print()    
    # i = 1
    # while(i<5):
    #     j = 1
    #     while(j<=5-i):
    #         print("*",end=" ")
    #         j+=1
    #     print() 
    #     i+=1    
    # i = 1
    # while(i<5):
    #     j = 1
    #     while(j<=5-i):
    #         print("#",end="")
    #         # print()
    #         j+=1
    #     j = 1
    #     while(j<=i):
    #         print("*",end="")
    #         j+=1    
    #     print()
    #     i+=1    
    i = 1
    while(i<5):
        j = 1
        while(j<i):
            print(" ",end="")
            j+=1
        j = 1
        while(j<5-i):
            print("*",end="")
            j+=1
        print()    
        i+=1        

