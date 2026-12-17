class Employee:
    def __init__ (self,emp_id,emp_name,basic_sal):
        self.emp_id=emp_id
        self.emp_name=emp_name
        self.basic_sal=basic_sal
        #print("Employee ID:",self.emp_id," Employee name:",self.emp_name," Basic:",self.basic_sal)
    def calculate_salary(self):
        self.hra=self.basic_sal*(0.2)
        self.da=self.basic_sal*(0.1)
        self.gross=self.basic_sal+self.hra+self.da
        return self.gross
    def display_employee_details(self):
        print("Employee ID:",self.emp_id," Employee name:",self.emp_name," Basic: ",self.basic_sal, "HRA:",self.hra,"DA:",self.da,"Gross salary",self.gross)

emp1 = Employee(101,"Rahul",50000)
emp1.calculate_salary()
emp1.display_employee_details()


# class BankAccount:
#     def __init__ (self, account_holder, account_number,balance):
#         self.account_holder=account_holder
#         self.account_number=account_number
#         self.balance=balance
#         print("Account holder:",account_holder)
#     def deposit(self,amount):
#         self.balance=self.balance+amount
#         print("Amount deposited:", amount,"Updated balance:",self.balance)
#     def withdraw(self,amount):
#         if amount < self.balance:
#             self.balance=self.balance-amount
#             print("Amount withdrawn:", amount,"Updated balance:",self.balance)
#         else:
#             print("Insufficient balance")
#     def display_balance(self):
#         print("Name:", self.account_holder, "Balance:", self.balance)

# a = BankAccount("Manish",78348957,10000)
# a.deposit(5000)
# a.withdraw(3000)
# a.withdraw(15000)
# a.display_balance()



# class Student:
#     def __init__(self, name, roll_number, marks):
#         self.name = name
#         self.roll_number = roll_number
#         self.marks = marks

#     def display_details(self):
#         print("Student Name:", self.name)
#         print("Roll Number:", self.roll_number)
#         print("Marks:", self.marks)
#         print()


# # Creating Student objects
# a = Student("Rahul", 101, 85)
# b = Student("Priya", 102, 92)

# # Calling instance methods
# a.display_details()
# b.display_details()


# class Student{
#     name
#     roll_number
#     marks
#     def __init__ Student(name, roll_number, marks):
#         name=self.name
#         roll_number=self.roll_number
#         marks=self.marks
    
#     def display_details():
#     print(name,roll_number,marks)
# }

# Student a = ("Rahul",101,85)
# Student b = ("Priya",102,92)

# a.display_details()
# b.display_details()
