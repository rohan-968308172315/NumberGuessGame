import random

no = random.randint(1,100)
# print(no)
print("==================================")
print("Guess The Number")
print("==================================")
i = 0
while True:
    guuess = int(input("Enter the Number : "))
    i += 1
    print("Your attempt count is : ",i)
    if guuess < no:
        print("To low")
    elif guuess > no:
        print("to high")
     
    elif guuess == no:
        print("Correct 🎉")
        print("End Game")
        break