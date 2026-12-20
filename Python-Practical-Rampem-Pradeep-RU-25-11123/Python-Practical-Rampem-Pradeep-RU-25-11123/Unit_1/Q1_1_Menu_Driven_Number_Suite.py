# Name: Rampem Pradeep
# Roll Number: RU-25-11123

import math
while True:
    print("\\n1.Prime 2.Armstrong/Palindrome 3.GCD/LCM 4.Pyramid 5.Future 6.Exit")
    try: choice = int(input("Choice: "))
    except ValueError:
        print("Enter a valid number."); continue
    if choice == 1:
        n = int(input("Positive number: "))
        if n < 2: print("Enter a number greater than 1."); continue
        factors, x = [], n
        for i in range(2, x + 1):
            while x % i == 0: factors.append(i); x //= i
        print("Prime factors:", factors)
        print("Prime" if len(factors) == 1 and factors[0] == n else "Not prime")
    elif choice == 2:
        n = int(input("Number: ")); s = str(abs(n))
        print("Armstrong" if sum(int(d)**len(s) for d in s) == abs(n) else "Not Armstrong")
        print("Palindrome" if s == s[::-1] else "Not palindrome")
    elif choice == 3:
        a, b = int(input("First number: ")), int(input("Second number: "))
        g = math.gcd(a, b); print("GCD:", g, "LCM:", abs(a*b)//g if g else 0)
    elif choice == 4:
        for i in range(1, int(input("Rows: "))+1):
            for j in range(1, i+1): print(j, end=" ")
            print()
    elif choice == 5: pass
    elif choice == 6: print("Exit"); break
    else: print("Invalid choice")
