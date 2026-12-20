# Name: Rampem Pradeep
# Roll Number: RU-25-11123

class Book:
    def __init__(self,isbn,title,author):
        self.isbn,self.title,self.author=isbn,title,author; self.available=True
    @staticmethod
    def valid_isbn(s): return s.isdigit() and len(s) in (10,13)
class Member:
    def __init__(self,name): self.name=name; self.borrowed=[]; self.fine=0
class Library:
    loan_days=14
    def __init__(self): self.books=[]; self.log=[]
    @classmethod
    def set_loan_days(cls,days): cls.loan_days=days
    def search(self,key): return [b for b in self.books if key.lower() in b.title.lower() or key.lower() in b.author.lower()]
    def issue(self,b,m):
        if not b.available: print("Book unavailable")
        elif len(m.borrowed)>=3: print("Borrowing limit reached")
        else: b.available=False; m.borrowed.append(b); self.log.append(m.name+" borrowed "+b.title); print("Issued")
    def return_book(self,b,m,days):
        if b not in m.borrowed: print("Book not borrowed by member"); return
        fine=max(0,days-self.loan_days)*5; m.fine+=fine; m.borrowed.remove(b); b.available=True
        self.log.append(m.name+" returned "+b.title); print("Returned. Fine:",fine)
lib=Library()
lib.books=[Book("1234567890","Python Basics","John"),Book("1234567891","Learning OOP","Smith")]
member=Member("Rampem")
while True:
    print("\\n1 Search 2 Issue 3 Return 4 Show books 5 Log 6 Exit")
    c=input("Choice: ")
    if c=="1":
        for b in lib.search(input("Title/author: ")): print(b.title,b.author,b.available)
    elif c=="2":
        for i,b in enumerate(lib.books): print(i,b.title,b.available)
        try: lib.issue(lib.books[int(input("Book number: "))],member)
        except (ValueError,IndexError): print("Invalid book number")
    elif c=="3":
        if not member.borrowed: print("No borrowed books")
        else:
            for i,b in enumerate(member.borrowed): print(i,b.title)
            try: lib.return_book(member.borrowed[int(input("Book number: "))],member,int(input("Days kept: ")))
            except (ValueError,IndexError): print("Invalid input")
    elif c=="4":
        for b in lib.books: print(b.title,"Available:",b.available)
    elif c=="5": print("\\n".join(lib.log) if lib.log else "No transactions")
    elif c=="6": break
    else: print("Invalid choice")
