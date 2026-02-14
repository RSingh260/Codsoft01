





#Task: Simple Calculator
while True:
    n1= float(input("Enter the number 1: "))
    n2= float(input("Enter the number 2: "))
    
    print("=== Basic arithmetic operation calculator===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    
    opt = input("Enter your choice : ")

    if opt =='1':
        result = n1 + n2
        print(n1, '+', n2, '=', result)
        
    elif opt =='2':
        result = n1 - n2
        print(n1, '-', n2, '=', result)

    elif opt =='3':
        result = n1 * n2
        print(n1, '*', n2, '=', result)
    
    elif opt =='4':
        if n2 != 0:
            result = n1 / n2
            print(n1, '/', n2, '=', result)   
        else:
            print ("Undefined! Cannot be divided by zero")
            
    else:
        print("Invalid input choice")

    qt= input("DO YOU WANT TO EXIT: Y / N-")    
    if qt == 'y' or qt =='Y':
        break
    else:
        continue
