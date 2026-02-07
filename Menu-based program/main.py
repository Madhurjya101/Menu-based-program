

def prime_composite():
    while True: 
        x = input("\nEnter the number you want to check (or exit): ")
        if x.lower()=="exit":
            print("Session ended !!")
            return
        try:
            n = int(x)
        except KeyboardInterrupt:
            print("\nPlease re-enter your number......")
            continue
        except Exception:
            print("Please enter integer number only.....")   
            continue
        if n<=1:
            print("Neither prime nor composite")
        else:
            is_prime = True
            for i in range (2,n):
                if n%i==0:
                    is_prime = False
                    break
            if is_prime == True:
                print("Prime")
            else:
                print("Composite")


def even_odd():
    while True:
        x = input("\nEnter the number you want to check (or exit): ")
        if x.lower()=="exit":
            print("\nSession ended !!\n")
            return
        try:
            n = int(x)
        except KeyboardInterrupt:
            print("\nPlease re-enter your number......")
            continue
        except Exception:
            print("Please enter integer number only.....")   
            continue  
        if n%2 == 0:
            print("Even")
        else:
            print("Odd")


def factorial():
    while True:
        x = input("\nEnter the number you want to calculate (or exit): ")
        if x.lower()=="exit":
            print("\nSession ended !!\n")
            return
        try:
            n = int(x)
            if n<0:
                print("Factorial not defined for negative numbers")
                continue
        except KeyboardInterrupt:
            print("\nPlease re-enter your number......")
            continue
        except Exception:
            print("Please enter integer number only.....")   
            continue 
        product = 1
        for i in range (1,n+1):
            product = product*i
        print(f"The factorial of {n} is {product}")




while True:
    
    print('''\nSelect one from below which you want -
    1. Prime or composite checker
    2. Even or Odd checker
    3. Factorial calculator
    4. Exit from system
        ''')
    
    try:
        a = int(input("\nEnter your choice here: "))
        if a<1 or a>4:
            print("Please enter your chosen number among 1/2/3/4.....")
            continue
    except KeyboardInterrupt:
        print("\nPlease re-enter your choice.....")
        continue
    except Exception:
        print("Please enter a valid choice")
        continue


    if a==1:
        print("\n\n\nPrime-composite checkeer activated.....  (type 'exit' to end this session)")
        prime_composite()
    elif a==2:
        print("\n\n\nEven-odd checker activated.....  (type 'exit' to end this session)")
        even_odd()
    elif a==3:
        print("\n\n\nFactorial calculator activated.....  (type 'exit' to end this session)")
        factorial()
    elif a==4:
        print("\n\nShuting down system...............\n")
        exit()




