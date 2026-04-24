#1.Bruete Force Approach

n =[5,3,2,2,1,5,5,7,5,10]
m =[10,111,1,9,5,67,2]

for num in m :
    count =0
    for x in n:
        if x == num:
            count +=1
    print(count)



#2.Using Hashing
n =[5,3,2,2,1,5,5,7,5,10]
m =[10,111,1,9,5,67,2]

# Step 1: Create hash list
hash_list=[0]*11

# Step 2: Store frequencies
for num in n :
    hash_list[num] +=1
# Step 3: Answer queries
for num in m:
    if num<1 or num>10:
        print(0)
    else:
        print(hash_list[num])


#3.Using Dictionary
n =[5,3,2,2,1,5,5,7,5,10]
m =[10,111,1,9,5,67,2]