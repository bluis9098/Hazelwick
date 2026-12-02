list=[23,87,21,45,90]

for i in range(len(list)):                   #number of passes
    for j in range(len(list)-1):                 #swaps
        if list[j] > list[j+1]:
            temp=list[j]
            list[j]=list[j+1]
            list[j+1]=temp

    print("Pass",i,":",list)
print("------------------------------------")
print("Final sorted list",list)


