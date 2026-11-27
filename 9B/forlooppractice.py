rounds=int(input("Enter the number of rounds you want to play:"))
total=0
count=0
for i in range(1,rounds+1):
    score=int(input("Enter your score for this round:"))
    total=total+score
    if score > 50:
        count=count+1
print(total)
print(count)