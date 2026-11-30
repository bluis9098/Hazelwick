list=[23,87,21,45,90,20]

for i in range(len(list)):                                #Number of passes
    for j in range(len(list)-1):                               #Iterate through the list
        if list[j] > list[j+1]:
            temp = list[j]
            list[j] = list[j+1]
            list[j+1] =  temp
    print("Pass",i+1,":",list)

print("--------------------------------------------------------------------------")
print(list)




