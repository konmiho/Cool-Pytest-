def main():     
    num1, num2 = GetNum()
    NumSum(num1, num2)
    NumDiff(num1, num2)
    NumProd(num1, num2)
    NumQuot(num1, num2)
    
def GetNum():
    while True:
        try:
            num1 = int(input("Enter a number (a): "))
            num2 = int(input("Enter a number (b): "))
            return num1, num2
        except ValueError:
            print("Invalid input. Please enter numbers only.\n")

def NumSum(num1, num2):
    print("The sum of the two numbers is: " + str(num1 + num2))

def NumDiff(num1, num2):
    if num2 > num1:
        print("The difference of the two numbers is: 0")
    else:
        print("The difference of the two numbers is: " + str(num1 - num2))

def NumProd(num1, num2):
    print("The product of the two numbers is: " + str(num1 * num2)) 

def NumQuot(num1, num2):
    if num2 == 0:
        print("number(a) cannot divide by zero.")
    else:
        print("The quotient of the two numbers is: " + str(int(num1 / num2)))         

if __name__ == "__main__":
    main()

