Squares = [1,4,9,16,25,36,49,64,81,100]

x = int(input("Enter a number to search :"))

for i in Squares:
    if i == x:
        print("Number found")
        break
else:
    print("Number not found")    