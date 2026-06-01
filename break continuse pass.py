#difference b/w break, continue and pass

#break is used to stop the loop completely.
#the continue is used to skip the current iteration and move to the next iteration.
#pass is a null statement.
#It does nothing, but it avoids errors when a block is empty.

'''a = 10
while a > 1:
    print(a)
    a = a - 1
    if a == 6:
        break'''

'''a = 10
while a > 1:
    a = a-1
    if a==6:
        break
    print(a)'''

'''for i in range(20):
    if i == 12:
        break
    print(i)'''

'''a = "Python"
if a == "h":#error for, while
    break
print(a)'''

'''a = "Python"
ffor i in a:
    if i == "h":
        break
    print(i)'''

#continue
'''a = 15
while a > 2:
    print(a)
    a = a - 1
    if a == 10:
        continue'''

'''a = 15
while a > 2:
    a = a - 1
    if a == 10:
        continue
    print(a)'''

'''for i in range(26):
    if i == 20:
        continue
    print(i)'''

'''a = "python"
for i in a:
    if i == 'h':
        continue
    print(i)'''

#pass is a placeholder(no use but needed)

'''a = 30
while a > 10:
    print(a)
    a = a-1
    if a == 15:
        pass'''

'''for i in range(15):
    if i == 8:
        pass
    print(i)'''


#task

account = 100000

while True:

    card = input("Insert the card : ")

    if card != 'c':
        print("Invalid card")
        continue

    print("------------- Welcome Keerthi -------------")

    password = int(input("Enter the password : "))

    if password != 1234:
        print("Incorrect password")
        continue

    print("1 - Balance")
    print("2 - Withdraw")
    print("3 - Exit")

    option = int(input("Enter option : "))

    if option == 1:
        print("Account balance is :", account)

    elif option == 2:
        amount = int(input("Enter amount : "))

        if amount <= account:
            account = account - amount
            print("Remaining balance :", account)
        else:
            print("Insufficient balance")

    elif option == 3:
        print("Thank You")
        break

    else:
        print("Invalid option")
