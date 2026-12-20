# Name: Rampem Pradeep
# Roll Number: RU-25-11123

import math
class NegativeSqrtError(Exception): pass
history = []
while True:
    print("\\n1 Add 2 Subtract 3 Multiply 4 Divide 5 Power 6 Sqrt 7 Log 8 Sin 9 Cos 10 History 11 Exit")
    try:
        c = int(input("Choice: "))
        if c == 11: break
        if c == 10:
            print(history); continue
        if c in (6,7,8,9):
            x = float(input("Number: "))
            if c == 6:
                if x < 0: raise NegativeSqrtError("Negative square root is not allowed")
                result = math.sqrt(x)
            elif c == 7: result = math.log(x)
            elif c == 8: result = math.sin(math.radians(x))
            else: result = math.cos(math.radians(x))
            expression = f"Operation {c} on {x}"
        elif c in (1,2,3,4,5):
            a,b = float(input("First: ")),float(input("Second: "))
            if c == 1: result=a+b
            elif c == 2: result=a-b
            elif c == 3: result=a*b
            elif c == 4: result=a/b
            else: result=a**b
            expression=f"{a}, operation {c}, {b}"
        else: print("Invalid choice"); continue
    except ZeroDivisionError: print("Cannot divide by zero.")
    except OverflowError: print("Result too large.")
    except (ValueError, NegativeSqrtError) as e: print("Error:",e)
    else:
        history.append((expression,result)); print("Result:",result)
    finally: print("Audit: calculation attempt completed.")
