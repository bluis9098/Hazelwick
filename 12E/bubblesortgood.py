list=[23,87,21,45,90]

swapped=True
passes=0

while swapped==True:
    swapped=False
    for j in range((len(list)-1)-passes):
        if list[j] > list[j+1]:
            temp=list[j]
            list[j]=list[j+1]
            list[j+1]=temp
            swapped=True
    passes=passes+1

print("List is sorted in",passes,"passes")
print("Sorted list is:",list)