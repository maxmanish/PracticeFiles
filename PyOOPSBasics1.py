#15###################################################################################################
from abc import ABC, abstractmethod
class DataQualityCheck(ABC):
    def __init__(self,table_name,total_records):
        self.table_name=table_name
        if total_records>=0:
            self.__total_records=total_records
        else:
            raise ValueError("Total records cannot be negative")

    @abstractmethod
    def validate(self):
        pass

    def get_total_records(self):
        return self.__total_records

    def display_details(self):
        print("Table name:",self.table_name,"| Total records:",self.__total_records) #self.get_total_records())

class NullCheck(DataQualityCheck):
    def __init__(self, table_name, total_records,null_count,allowed_null_percentage):
        super().__init__(table_name, total_records)
        if null_count>=0 and null_count <= total_records:
            self.null_count=null_count
        else:
            raise ValueError("NULL count cannot be negative and cannot exceed total records")
        if 0 <= allowed_null_percentage <= 100:
            self.allowed_null_percentage=allowed_null_percentage
        else:
            raise ValueError("Allowed NULL percentage must be between 0 and 100")

    def validate(self):
        if self.get_total_records()==0 and self.null_count==0:
            return "Pass"
        null_percent=(self.null_count/self.get_total_records())*100
        return "Pass" if null_percent <=self.allowed_null_percentage else "Fail"

    def display_details(self):
        super().display_details()
        print("NULL count:",self.null_count,
              "| Allowed NULL %:",self.allowed_null_percentage,
              "| NULL check validation result:",self.validate(),"\n")

class DuplicateCheck(DataQualityCheck):
    def __init__(self, table_name, total_records,duplicate_count,allowed_duplicate_count):
        super().__init__(table_name, total_records)
        if duplicate_count>=0 and duplicate_count <= total_records:
            self.duplicate_count=duplicate_count
        else:
            raise ValueError("Duplicate count cannot be negative and cannot exceed total records")
        if allowed_duplicate_count>=0:
            self.allowed_duplicate_count=allowed_duplicate_count
        else:
            raise ValueError("Allowed duplicate count cannot be negative")

    def validate(self):
        #if self.get_total_records()==0 and self.duplicate_count <= self.allowed_duplicate_count:
        #    return "Pass"
        return "Pass" if self.duplicate_count <= self.allowed_duplicate_count else "Fail"

    def display_details(self):
        super().display_details()
        print("Duplicate count:",self.duplicate_count,
              "| Allowed duplicate count:",self.allowed_duplicate_count,
              "| Duplicate check validation result:",self.validate(),"\n")

nc1 = NullCheck("ServiceNow_Incidents",10000,150,2)
nc2 = NullCheck("Qualtrics_Survey",5000,200,3)
dc1 = DuplicateCheck("Ramco_Employees",8000,15,20)
dc2 = DuplicateCheck("SharePoint_Documents",3000,50,10)

ls1 = [nc1,nc2,dc1,dc2]
passcount=0
failcount=0
failedTables = []
for val in ls1:
    val.display_details()
    result=val.validate()
    if result == "Pass":
        passcount+=1
    elif result == "Fail":
        failcount+=1
        failedTables.append(val.table_name)

print("Total Pass count:",passcount,"| Total Fail count:",failcount,"| Failed table names:",*failedTables, sep=", ")



#14###################################################################################################
# from abc import ABC, abstractmethod
# class DataValidator(ABC):
#     def __init__(self,source_name,source_count,target_count):
#         self.source_name=source_name
#         if source_count>=0:
#             self.__source_count=source_count
#         else:
#             raise ValueError("Source count cannot be negative")
#         if target_count>=0:
#             self.__target_count=target_count
#         else:
#             raise ValueError("Target count cannot be negative")
    
#     def get_source_count(self):
#         return self.__source_count

#     def get_target_count(self):
#         return self.__target_count
    
#     @abstractmethod
#     def validate(self):
#         pass

#     def display_details(self):
#         print("Source name:",self.source_name,", Source count:",self.__source_count," ,Target count:",self.__target_count)

# class CountValidator(DataValidator):
#     def __init__(self, source_name, source_count, target_count):
#         super().__init__(source_name, source_count, target_count)

#     def validate(self):
#         if self.get_source_count()==self.get_target_count():
#             return "Pass"
#         # elif self.get_source_count() == 0 and self.get_target_count() == 0:
#         #     return "Pass"
#         else:
#             return "Fail"

#     def display_details(self):
#         super().display_details()
#         print("Count validation result:",self.validate(),"\n")

# class ThresholdValidator(DataValidator):
#     def __init__(self, source_name, source_count, target_count,threshold_percentage):
#         super().__init__(source_name, source_count, target_count)
#         if 0 <= threshold_percentage <= 100:
#             self.threshold_percentage=threshold_percentage
#         else:
#             raise ValueError("Provide threshold percentage between 0 and 100 (both numbers inclusive)")

#     def validate(self):
#         if self.get_source_count() == 0:
#             return "Pass" if self.get_target_count() == 0 else "Fail"
#         else:
#             percent_diff = ((abs(self.get_source_count()-self.get_target_count()))/self.get_source_count())*100
#             if percent_diff <= self.threshold_percentage:
#                 #print("Percent difference:",self.percent_diff)
#                 return "Pass"
#             else:
#                 #print("Percent difference:",self.percent_diff)
#                 return "Fail"

#     def display_details(self):
#         super().display_details()
#         print("Threshold percent:",self.threshold_percentage,", Threshold validation result:",self.validate(),"\n")

# c1 = CountValidator("ServiceNow",10000,10000)
# c2 = CountValidator("Qualtrics",8000,7950)
# th1 = ThresholdValidator("Ramco",20000,19900,1)
# th2 = ThresholdValidator("SharePoint",5000,4800,2)

# # c1.display_details()
# # c2.display_details()
# # th1.display_details()
# # th2.display_details()

# ls1 = [c1,c2,th1,th2]
# passcount=0
# failcoount=0
# for val in ls1:
#     val.display_details()
#     if val.validate() == "Pass":
#         passcount+=1
#     elif val.validate() == "Fail":
#         failcoount+=1

# print("How many validations passed?:",passcount,"| How many validations failed?:",failcoount)


#13###################################################################################################
# from abc import ABC, abstractmethod
# class Employee(ABC):
#     def __init__(self,emp_id,emp_name):
#         self.emp_id=emp_id
#         self.emp_name=emp_name
    
#     @abstractmethod
#     def calculate_salary(self):
#         pass

#     def display_details(self):
#         print("Employee ID:",self.emp_id,", Employee name:",self.emp_name)

# class FullTimeEmployee(Employee):
#     def __init__(self,emp_id,emp_name,basic_salary,bonus):
#         super().__init__(emp_id,emp_name)
#         if basic_salary>=0:
#             self.basic_salary=basic_salary
#         else:
#             raise ValueError("Basic salary cannot be negative")
#         if bonus>=0:
#             self.bonus=bonus
#         else:
#             raise ValueError("Bonus cannot be negative")

#     def calculate_salary(self):
#         return self.basic_salary+self.bonus

#     def display_details(self):
#         super().display_details()
#         print("Total salary:",self.calculate_salary(),"\n")

# class ContractEmployee(Employee):
#     def __init__(self, emp_id, emp_name,hourly_rate,hours_worked):
#         super().__init__(emp_id, emp_name)
#         if hourly_rate>0:
#             self.hourly_rate=hourly_rate
#         else:
#             raise ValueError("Hourly rate must be greater than zero")
#         if hours_worked>0:
#             self.hours_worked=hours_worked
#         else:
#             raise ValueError("Hours worked must be greater than zero")

#     def calculate_salary(self):
#         return self.hourly_rate*self.hours_worked

#     def display_details(self):
#         super().display_details()
#         print("Total salary:",self.calculate_salary(),"\n")

# fte1 = FullTimeEmployee(101,"Manish",80000,15000)
# ce1 = ContractEmployee(102,"Rahul",500,160)

# # fte1.display_details()
# # ce1.display_details()

# #ls1 = []
# #ls1.append(fte1)
# #ls1.append(ce1)
# employees = [fte1,ce1]
# #print(ls1)

# total_payroll=0

# for employee in employees:
#     print("Total salary for:",employee.emp_name,"=",employee.calculate_salary())
#     employee.display_details()
#     total_payroll += employee.calculate_salary()

# print("Combined payroll",total_payroll)


#12###################################################################################################
# class Customer:
#     def __init__(self,customer_id,customer_name,credit_score):
#         self.customer_id=customer_id
#         self.customer_name=customer_name
#         if 300 <= credit_score <= 900:
#             self.credit_score=credit_score
#         else:
#             raise ValueError("Credit score must be in 300 to 900 range")

#     def display_customer(self):
#         print("Customer ID:",self.customer_id,", Customer name:",self.customer_name,", Credit score:",self.credit_score)

# class Loan:
#     def __init__(self,loan_amount,interest_rate,loan_year):
#         if loan_amount>0:
#             self.__loan_amount=loan_amount
#         else:
#             raise ValueError("Loan amount must be greater than zero")
#         if interest_rate>=0:
#             self.interest_rate=interest_rate
#         else:
#             raise ValueError("Interest rate must be greater than or equal to zero")
#         if loan_year>0:
#             self.loan_year=loan_year
#         else:
#             raise ValueError("Loan year must be greater than zero")

#     def calculate_interest(self):
#         return self.__loan_amount*self.interest_rate*self.loan_year/100

#     def calculate_total(self):
#         return self.__loan_amount+self.calculate_interest()

#     def display_loan(self):
#         print("Loan amount:",self.__loan_amount,", Interest rate:",self.interest_rate,", Loan year:",self.loan_year,
#               ", Interest amount:",self.calculate_interest()) #,", Total amount:",self.calculate_total())

# class LoanAccount(Customer,Loan):
#     def __init__(self, customer_id, customer_name, credit_score,loan_amount,interest_rate,loan_year,processing_fee):
#         Customer.__init__(self,customer_id, customer_name, credit_score)
#         Loan.__init__(self,loan_amount,interest_rate,loan_year)
#         if processing_fee>=0:
#             self.processing_fees=processing_fee
#         else:
#             raise ValueError("Processing fee must be greater than or equal to zero")

#     def calculate_total(self):
#         return super().calculate_total()+self.processing_fees

#     def display_report(self):
#         self.display_customer()
#         self.display_loan()
#         print("Processing fees:",self.processing_fees,", Total repayment:",self.calculate_total())

# la1 = LoanAccount(101,"Manish",780,500000,8,5,2000)
# la1.display_report()


#11###################################################################################################
# class Product:
#     def __init__(self,product_id,product_name,price):
#         self.product_id=product_id
#         self.product_name=product_name
#         if price>=0:
#             self.price=price
#         else:
#             raise ValueError("Price can not be negative")
    
#     def calculate_price(self,quantity):
#         return self.price*quantity

#     def display_product(self):
#         print("Product ID:",self.product_id,", Product name:",self.product_name,", Price:",self.price)

# class Delivery:
#     def __init__(self,delivery_distance,delivery_charge_per_km):
#         if delivery_distance>=0:
#             self.delivery_distance=delivery_distance
#         else:
#             raise ValueError("delivery_distance can not be negative")
#         if delivery_charge_per_km>=0:
#             self.delivery_charge_per_km=delivery_charge_per_km
#         else:
#             raise ValueError("delivery_charge_per_km can not be negative")

#     def calculate_delivery_charge(self):
#         return self.delivery_charge_per_km*self.delivery_distance

#     def display_delivery(self):
#         print("Delivery distance:",self.delivery_distance,", Delivery charge per km:",self.delivery_charge_per_km,", Delivery charge:",self.calculate_delivery_charge())

# class Order (Product, Delivery):
#     def __init__(self, product_id, product_name, price,delivery_distance,delivery_charge_per_km,quantity):
#         Product.__init__(self,product_id, product_name, price)
#         Delivery.__init__(self,delivery_distance,delivery_charge_per_km)
#         if quantity>0:
#             self.quantity=quantity
#         else:
#             raise ValueError("Quantity can not be zero or less")

#     def calculate_price(self):
#         return super().calculate_price(self.quantity)+self.calculate_delivery_charge()

#     def display_order(self):
#         self.display_product()
#         self.display_delivery()
#         print("Total order amount:",self.calculate_price())

# or1 = Order(101,"Laptop",50000,15,20,2)
# or1.display_order()


#10###################################################################################################
# class Employee:
#     def __init__(self,emp_id,emp_name,basic_salary):
#         self.emp_id=emp_id
#         self.emp_name=emp_name
#         if basic_salary>=0:
#             self.basic_salary=basic_salary
#         else:
#             raise ValueError("Salary can not be negative")
#     def calculate_salary(self):
#         return self.basic_salary
    
#     def display_details(self):
#         print("Emp ID:", self.emp_id,"| Emp name:", self.emp_name,"| Basic salary:",self.basic_salary)

# class Performance:
#     def __init__(self,rating,bonus_percentage):
#         if 1 <= rating <= 5:
#             self.rating=rating
#         else:
#             raise ValueError("Rating must be between 1 to 5")
#         if 0 <= bonus_percentage <= 100:
#             self.bonus_percentage=bonus_percentage
#         else:
#             raise ValueError("Bonus percentage must be between 0 to 100")

#     def calculate_bonus(self,basic_salary):
#         return self.bonus_percentage*basic_salary/100

#     def display_performance(self):
#         print("Rating:",self.rating,"| Bonus percentage:",self.bonus_percentage)

# class EmployeeReport(Employee, Performance):
#     def __init__(self, emp_id, emp_name, basic_salary,rating,bonus_percentage):
#         Employee.__init__(self,emp_id, emp_name, basic_salary)
#         Performance.__init__(self,rating,bonus_percentage)

#     def calculate_salary(self):
#         return super().calculate_salary()+super().calculate_bonus(self.basic_salary)

#     def display_report(self):
#         super().display_details()
#         super().display_performance()
#         print("Total salary:",self.calculate_salary())

# em1 = EmployeeReport(101,"Manish",80000,4,15)
# em1.display_report()



#9####################################################################################################
# class Product:
#     def __init__(self,product_id,product_name,price):
#         self.product_id=product_id
#         self.product_name=product_name
#         if price>=0:
#             self.price=price
#         else:
#             raise ValueError("Price can not be negative")
#     def calculate_price(self):
#         return self.price

#     def display_details(self):
#         print("Product ID:",self.product_id,"| Product name:",self.product_name,"| Price:",self.price)

# class ElectronicProduct(Product):
#     def __init__(self, product_id, product_name, price,warranty_cost):
#         super().__init__(product_id, product_name, price)
#         if warranty_cost>=0:
#             self.warranty_cost = warranty_cost
#         else:
#             raise ValueError("Warranty cost can not be negative")

#     def calculate_price(self):
#         return (super().calculate_price()+self.warranty_cost)

#     def display_details(self):
#         super().display_details()
#         print("Warranty cost:",self.warranty_cost,"| Total price:",self.calculate_price())

# class Laptop(ElectronicProduct):
#     def __init__(self, product_id, product_name, price, warranty_cost,software_cost):
#         super().__init__(product_id, product_name, price, warranty_cost)
#         if software_cost>=0:
#             self.software_cost=software_cost
#         else:
#             raise ValueError("Software cost can not be negative")

#     def calculate_price(self):
#         return (super().calculate_price()+self.software_cost)

#     def display_details(self):
#         super().display_details()
#         print("Software cost:",self.software_cost)

# pr1 = Product(101,"office chair",5000)
# ep1 = ElectronicProduct(102,"Smart TV",40000,3000)
# lp1 = Laptop(103,"Dell Laptop",65000,5000,8000)

# print("Product price:",pr1.calculate_price())
# pr1.display_details()

# print("Electronic Product price:",ep1.calculate_price())
# ep1.display_details()

# print("Laptop price:",lp1.calculate_price())
# lp1.display_details()


#8####################################################################################################
# class Employee:
#     def __init__(self,emp_id,emp_name,basic_salary):
#         self.emp_id=emp_id
#         self.emp_name=emp_name
#         if basic_salary>=0:
#             self.basic_salary=basic_salary
#         else:
#             raise ValueError("Basic salary can not be negative")

#     def calculate_salary(self):
#         return self.basic_salary

#     def display_details(self):
#         print("Emp ID:",self.emp_id,"| Emp name:",self.emp_name,"| Basic salary:",self.basic_salary)

# class Manager(Employee):
#     def __init__(self, emp_id, emp_name, basic_salary,bonus):
#         super().__init__(emp_id, emp_name, basic_salary)
#         if bonus>=0:
#             self.bonus=bonus
#         else:
#             raise ValueError("Bonus can not be negative")

#     def calculate_salary(self):
#         return super().calculate_salary()+self.bonus

#     def display_details(self):
#         print("Emp ID:",self.emp_id,"| Emp name",self.emp_name,"| Basic salary:",self.basic_salary,
#               "| Bonus",self.bonus,"| Total salary:",self.calculate_salary())

# class SeniorManager(Manager):
#     def __init__(self, emp_id, emp_name, basic_salary, bonus, performance_bonus):
#         super().__init__(emp_id, emp_name, basic_salary, bonus)
#         if performance_bonus>=0:
#             self.performance_bonus=performance_bonus
#         else:
#             raise ValueError("Performance bonus can not be negative")

#     def calculate_salary(self):
#         return super().calculate_salary()+self.performance_bonus

#     # def display_details(self):
#     #         print("Emp ID:",self.emp_id,"| Emp name:",self.emp_name,"| Basic salary:",self.basic_salary,
#     #               "| Bonus:",self.bonus,"| Performance bonus:",self.performance_bonus,"| Total salary:",self.calculate_salary())

#     def display_details(self):
#         super().display_details()
#         print("Performance bonus:",self.performance_bonus)

# em1 = Employee(101,"Rahul",40000)
# mgr1 = Manager(102,"Manish",70000,15000)
# smgr1 = SeniorManager(103,"Amit",100000,25000,20000)

# print(em1.emp_name,"salary =",em1.calculate_salary())
# em1.display_details()

# print(mgr1.emp_name,"salary =",mgr1.calculate_salary())
# mgr1.display_details()

# print(smgr1.emp_name,"salary =",smgr1.calculate_salary())
# smgr1.display_details()


#7####################################################################################################
# class Book:
#     def __init__(self,book_id,book_title,price):
#         self.book_id=book_id
#         self.book_title=book_title
#         if price>=0:
#             self.price=price
#         else:
#             raise ValueError("Book price can not be negative")

#     def calculate_price(self,quantity):
#         if quantity>0:
#             return self.price*quantity
#         else:
#             raise ValueError("Quantity can not be zero or negative")

#     def display_details(self):
#         print("Book ID:",self.book_id,"| Title:",self.book_title,"| Price:",self.price)

# class EBook(Book):
#     def __init__(self, book_id, book_title, price,download_fee):
#         super().__init__(book_id, book_title, price)
#         if download_fee>=0:
#             self.download_fee=download_fee
#         else:
#             raise ValueError("download fee can not be negative")

#     def calculate_price(self, quantity):
#         if quantity>0:
#             return (super().calculate_price(quantity)+self.download_fee)
#         else:
#             raise ValueError("Quantity must be greater than zero")

#     def display_details(self):
#         print("Book ID:",self.book_id,"| Title:",self.book_title,"| Price:",self.price,"| Download fee:",self.download_fee)

# bk1 = Book(101,"Python Basics",500)
# ebk1 = EBook(102,"Advanced Python",800,100)

# print(bk1.calculate_price(3))
# bk1.display_details()

# print(ebk1.calculate_price(2))
# ebk1.display_details()


#6####################################################################################################
# class Vehicle:
#     def __init__(self,vehicle_id,vehicle_name,rental_price_per_day):
#         self.vehicle_id=vehicle_id
#         self.vehicle_name=vehicle_name
#         if rental_price_per_day < 0:
#             raise ValueError("rental price per day can not be negative")
#         else:
#             self.rental_price_per_day=rental_price_per_day

#     def calculate_rent(self,days):
#         if days>0:
#             return self.rental_price_per_day*days
#         else:
#             raise ValueError("Rental days can not be zero or negative")

#     def display_details(self):
#         print("vehicle ID:",self.vehicle_id,"| Name:",self.vehicle_name,"| Rental price:",self.rental_price_per_day)

# class Car(Vehicle):
#     def __init__(self, vehicle_id, vehicle_name, rental_price_per_day,insurance_per_day):
#         super().__init__(vehicle_id, vehicle_name, rental_price_per_day)
#         if insurance_per_day < 0:
#             raise ValueError("insurance per day can not be negative")
#         else:
#             self.insurance_per_day=insurance_per_day

#     def calculate_rent(self, days):
#         if days>0:
#             return (super().calculate_rent(days)+(self.insurance_per_day*days))
#         else:
#             raise ValueError("Rental days can not be zero or negative")

#     def display_details(self):
#         print ("vehicle ID:",self.vehicle_id,"| Name:",self.vehicle_name,"| Rental price:",self.rental_price_per_day,"| Insurance per day:",self.insurance_per_day)

# veh1 = Vehicle(101,"Bike",500)
# print("Rent is:",veh1.calculate_rent(4.5))
# veh1.display_details()

# car1 = Car(102,"Honda City",2000,120)
# print("Rent is:",car1.calculate_rent(6))
# car1.display_details()


#5####################################################################################################
# class Employee:
#     def __init__(self,emp_id,emp_name,basic_salary):
#         self.emp_id=emp_id
#         self.emp_name=emp_name
#         if (basic_salary>=0):
#             self.basic_salary=basic_salary
#         else:
#             raise ValueError("Basic salary cannot be negative")
#     def calculate_salary(self):
#         return self.basic_salary
#     def display_details(self):
#         print("Emp ID:",self.emp_id,"Name:",self.emp_name,"Basic salary:",self.basic_salary)
# class Manager (Employee):
#     def __init__(self,emp_id,emp_name,basic_salary,bonus):
#         super().__init__(emp_id,emp_name,basic_salary)
#         if bonus>=0:
#             self.bonus=bonus
#         else:
#             raise ValueError("Bonus can not be negative")
#     def calculate_salary(self):
#         return super().calculate_salary()+self.bonus
#     def display_details(self):
#         print("Emp ID:",self.emp_id,"Name:",self.emp_name,"Basic salary:",super().calculate_salary(),"Bonus:",self.bonus,"Total salary",self.calculate_salary())

# emp1 = Employee(101,"Rahul",40000)
# mgr1 = Manager(102,"Manish",70000,20000)

# emp1.display_details()
# mgr1.display_details()

#4####################################################################################################
# class BankAccount:
#     def __init__(self,acc_num,acc_holder,balance):
#         self.acc_num=acc_num
#         self.acc_holder=acc_holder
#         if balance<0:
#             #self.__balance=balance
#             #print("Cannot have negative balance")
#             raise ValueError("Initial balance cannot be negative")
#         else:
#             self.__balance=balance
#     def deposit(self,amount):
#         if amount>0:
#             self.__balance=self.__balance+amount
#             print("Deposited:",amount,"Updated Balance:",self.__balance)
#         else:
#             print("deposit amount cannot be 0 or less")
#     def withdraw(self,amount):
#         if (amount>0 and amount<=self.__balance):
#             self.__balance=self.__balance-amount
#             print("Withdrawn:",amount,"Updated Balance:",self.__balance)
#         elif amount<=0:
#             print("withdraw amount:",amount,"-> cannot be 0 or less")
#         elif amount>0 and amount>self.__balance:
#             print("withdraw amount:",amount,"-> cannot be greater than balance")
#     def check_bal(self):
#         print("The current balance is:",self.__balance)

# a = BankAccount(1001,"Manish",400)
# a.deposit(5000)
# a.withdraw(3000)
# a.withdraw(0)
# a.withdraw(-500)
# a.withdraw(1000000)
# a.check_bal()

#3#######################################################################################################
# class Employee:
#     def __init__ (self,emp_id,emp_name,basic_sal):
#         self.emp_id=emp_id
#         self.emp_name=emp_name
#         self.basic_sal=basic_sal
#         self.hra=0
#         self.da=0
#         self.gross=0
#         #print("Employee ID:",self.emp_id," Employee name:",self.emp_name," Basic:",self.basic_sal)
#     def calculate_salary(self):
#         self.hra=self.basic_sal*(0.2)
#         self.da=self.basic_sal*(0.1)
#         self.gross=self.basic_sal+self.hra+self.da
#         #return self.gross
#     def display_employee_details(self):
#         print("Employee ID:",self.emp_id," Employee name:",self.emp_name," Basic: ",self.basic_sal, "HRA:",self.hra,"DA:",self.da,"Gross salary",self.gross)

# emp1 = Employee(101,"Rahul",50000)
# #emp1.calculate_salary()
# emp1.display_employee_details()

#2#######################################################################################################
# class BankAccount:
#     def __init__ (self, account_holder, account_number,balance):
#         self.account_holder=account_holder
#         self.account_number=account_number
#         self.__balance=balance
#         print("Account holder:",account_holder)
#     def deposit(self,amount):
#         self.__balance=self.__balance+amount
#         print("Amount deposited:", amount,"Updated balance:",self.__balance)
#     def withdraw(self,amount):
#         if amount < self.__balance:
#             self.__balance=self.__balance-amount
#             print("Amount withdrawn:", amount,"Updated balance:",self.__balance)
#         else:
#             print("Insufficient balance")
#     def display_balance(self):
#         print("Name:", self.account_holder, "Balance:", self.__balance)

# a = BankAccount("Manish",78348957,10000)
# a.deposit(5000)
# a.withdraw(3000)
# a.withdraw(15000)
# a.display_balance()


#1#######################################################################################################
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
