
x = int(input())
nums=[]

for i in range(x+1):
    nums.append(i)
    print('*' * i)
    if i == x:
        for j in range(x-1,0,-1):
            nums.append(j)
            print('*' * j)
    #while i>0:
        #i-=1
        #nums.append(i)
        #print('*' * i)

print(nums)


