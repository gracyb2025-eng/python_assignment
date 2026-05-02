# Class 1: Car
class Car:
    def __init__(self, brand, model, year, color, engine, fuel_type, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.engine = engine
        self.fuel_type = fuel_type
        self.price = price

# Create 4 Car objects
car1 = Car("Toyota", "Corolla", 2022, "White", "1.8L", "Petrol", 25000)
car2 = Car("Tesla", "Model 3", 2023, "Red", "Electric", "Electric", 45000)
car3 = Car("Ford", "Mustang", 2021, "Blue", "5.0L V8", "Petrol", 55000)
car4 = Car("BMW", "X5", 2024, "Black", "3.0L Turbo", "Diesel", 60000)


# Class 2: Student
class Student:
    def __init__(self, name, age, student_id, major, gpa, year, email):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.major = major
        self.gpa = gpa
        self.year = year
        self.email = email

# Create 4 Student objects
student1 = Student("Alice", 20, "S001", "Computer Science", 3.8, "Sophomore", "alice@uni.edu")
student2 = Student("Bob", 22, "S002", "Mechanical Engineering", 3.5, "Senior", "bob@uni.edu")
student3 = Student("Charlie", 19, "S003", "Business", 3.2, "Freshman", "charlie@uni.edu")
student4 = Student("Diana", 21, "S004", "Mathematics", 3.9, "Junior", "diana@uni.edu")


# Class 3: Book
class Book:
    def __init__(self, title, author, isbn, publisher, year, genre, price):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publisher = publisher
        self.year = year
        self.genre = genre
        self.price = price

# Create 4 Book objects
book1 = Book("1984", "George Orwell", "9780451524935", "Penguin", 1949, "Dystopian", 15.99)
book2 = Book("The Hobbit", "J.R.R. Tolkien", "9780345339683", "HarperCollins", 1937, "Fantasy", 12.99)
book3 = Book("Clean Code", "Robert C. Martin", "9780132350884", "Prentice Hall", 2008, "Programming", 39.99)
book4 = Book("Sapiens", "Yuval Noah Harari", "9780062316097", "Harper", 2011, "History", 19.99)


# Class 4: Employee
class Employee:
    def __init__(self, name, emp_id, department, position, salary, hire_date, email):
        self.name = name
        self.emp_id = emp_id
        self.department = department
        self.position = position
        self.salary = salary
        self.hire_date = hire_date
        self.email = email

# Create 4 Employee objects
emp1 = Employee("John Doe", "E001", "IT", "Software Engineer", 70000, "2020-05-10", "john@company.com")
emp2 = Employee("Jane Smith", "E002", "HR", "HR Manager", 65000, "2018-03-15", "jane@company.com")
emp3 = Employee("Mike Johnson", "E003", "Finance", "Accountant", 55000, "2019-07-20", "mike@company.com")
emp4 = Employee("Emily Davis", "E004", "Marketing", "Marketing Specialist", 60000, "2021-01-12", "emily@company.com")
