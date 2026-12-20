# Name: Rampem Pradeep
# Roll Number: RU-25-11123

operations = 0
def fib(n):
    global operations
    operations += 1
    return n if n <= 1 else fib(n-1) + fib(n-2)
def factorial(n):
    global operations
    operations += 1
    return 1 if n <= 1 else n * factorial(n-1)
def recursive_sum(a):
    global operations
    operations += 1
    return 0 if not a else a[0] + recursive_sum(a[1:])
def binary_search(a, x, low=0, high=None):
    if high is None: high = len(a)-1
    if low > high: return -1
    mid = (low+high)//2
    if a[mid] == x: return mid
    return binary_search(a,x,low,mid-1) if x<a[mid] else binary_search(a,x,mid+1,high)
def greet(name="Student"): return "Hello " + name
def details(name, course): return f"{name} studies {course}"
print("1 Fibonacci 2 Factorial 3 Recursive sum 4 Binary search 5 Pipeline")
choice = input("Choice: ")
if choice == "1":
    n = int(input("Terms: ")); print([fib(i) for i in range(n)])
elif choice == "2": print("Factorial:", factorial(int(input("Number: "))))
elif choice == "3":
    a = list(map(int,input("Numbers: ").split())); print("Sum:",recursive_sum(a))
elif choice == "4":
    a = sorted(map(int,input("Numbers: ").split())); x = int(input("Search: ")); print("Index:",binary_search(a,x))
elif choice == "5":
    a = list(map(int,input("Numbers: ").split()))
    clean = list(filter(lambda x:x>=0,a)); even = list(filter(lambda x:x%2==0,clean))
    print("Cleaned:",clean); print("Even:",even)
    print("Squared:",list(map(lambda x:x*x,even)))
    print("Discounted:",list(map(lambda x:round(x*.9,2),even)))
    print(greet()); print(details(course="Python",name="Rampem"))
else: print("Invalid choice")
print("Recursive operations:",operations)
