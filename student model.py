class Student:

    def __init__(self, roll_no, name, age, course, email, phone):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course
        self.email = email
        self.phone = phone

    # Getter Methods
    def get_roll_no(self):
        return self.roll_no

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def get_course(self):
        return self.course

    # Setter Methods
    def set_name(self, name):
        self.name = name

    def set_age(self, age):
        self.age = age

    def set_course(self, course):
        self.course = course

    # Display Student Information
    def display(self):
        print("Student Information")
        print("---------------------------")
        print("Roll No :", self.roll_no)
        print("Name    :", self.name)
        print("Age     :", self.age)
        print("Course  :", self.course)
        print("Email   :", self.email)
        print("Phone   :", self.phone)


# Creating Student Objects

s1 = Student(101, "Rahul", 20, "Python", "rahul@gmail.com", "9876543210")

s2 = Student(102, "Priya", 21, "Java", "priya@gmail.com", "9876543211")

# Display Information
s1.display()
print()
s2.display()