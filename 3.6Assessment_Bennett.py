def functionOne():
    print("My Student ID is marben1584")

def functionTwo():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 + num2
    print(f"The sum of {num1} and {num2} is {result}.")
    return result

def functionThree(sumValue):
    if sumValue > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")

    numericStudentId = 1584
    return numericStudentId

def main():
    functionOne() # Call functionOne
    returnedSum = functionTwo() # Call functionTwo and store its return value
    returnedIdNumber = functionThree(returnedSum) # Call functionThree passing the sum and storing its return value    
    print(f"functionThree returned the value of {returnedIdNumber}.") # Print the value returned by functionThree

main()

    
