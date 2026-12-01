list=[23,87,21,45,90]

Swapped=True
passes=0

while Swapped == True:
    Swapped = False
    for i in range((len(list)-1)-passes):
        if list[i] > list[i+1]:
            temp=list[i]
            list[i]=list[i+1]
            list[i+1]=temp
            Swapped = True
    
    passes=passes+1
    print(list)
print("list sorted in ",passes,"passes")
print("Sorted list is:",list)

