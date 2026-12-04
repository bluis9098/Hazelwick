list=[23,87,21,45,90]

for i in range(1,len(list)):
    key=list[i]
    j=i
    while j > 0 and list[j-1] > key:
        list[j]=list[j-1]
        j=j-1
        
    list[j]=key

print(list)