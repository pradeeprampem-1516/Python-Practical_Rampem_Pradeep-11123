# Name: Rampem Pradeep
# Roll Number: RU-25-11123

class Employee:
    def __init__(self,emp_id,name,department,base_salary):
        self.emp_id,self.name,self.department,self.base_salary=emp_id,name,department,base_salary
    def calculate_salary(self): return self.base_salary
    def display_info(self): print(self.emp_id,self.name,self.department,self.calculate_salary())
class FullTimeEmployee(Employee):
    def __init__(self,*args,hra,da,bonus):
        super().__init__(*args); self.hra,self.da,self.bonus=hra,da,bonus
    def calculate_salary(self): return self.base_salary+self.hra+self.da+self.bonus
class PartTimeEmployee(Employee):
    def __init__(self,emp_id,name,department,rate,hours):
        super().__init__(emp_id,name,department,0); self.rate,self.hours=rate,hours
    def calculate_salary(self): return self.rate*self.hours
class Intern(Employee):
    def __init__(self,emp_id,name,department,stipend,attendance):
        super().__init__(emp_id,name,department,0); self.stipend,self.attendance=stipend,attendance
    def calculate_salary(self): return self.stipend*self.attendance/100
staff=[FullTimeEmployee("E01","Aman","IT",30000,hra=5000,da=3000,bonus=2000),
       PartTimeEmployee("E02","Riya","HR",500,40),Intern("E03","Karan","IT",12000,90)]
print("MONTHLY PAYROLL")
total=0
for e in staff: e.display_info(); total+=e.calculate_salary()
print("Total expenditure: Rs.",round(total,2))
