class Student:

    def __init__(self, name, sap_id, phy, chem, maths):
        self.name = name
        self.sap_id = sap_id
        self.phy = phy
        self.chem = chem
        self.maths = maths

    def display(self):
        print("\nStudent Details:")
        print("Name:", self.name)
        print("SAP ID:", self.sap_id)
        print("Physics:", self.phy)
        print("Chemistry:", self.chem)
        print("Maths:", self.maths)

    def percentage(self):
        total = self.phy + self.chem + self.maths
        percent = total / 3
        return percent

    def result(self):
        if self.phy > 40 and self.chem > 40 and self.maths > 40:
            return "Pass"
        else:
            return "Fail"


# Create list for students
students = []

# Take input for 3 students
for i in range(3):
    print(f"\nEnter details of student {i+1}:")
    name = input("Enter name: ")
    sap_id = input("Enter SAP ID: ")
    phy = int(input("Enter Physics marks: "))
    chem = int(input("Enter Chemistry marks: "))
    maths = int(input("Enter Maths marks: "))

    s = Student(name, sap_id, phy, chem, maths)
    students.append(s)


# Display all student details
print("\n--- All Students Details ---")
for s in students:
    s.display()
    print("Percentage:", s.percentage())
    print("Result:", s.result())


# Function to calculate class average
def class_average(students):
    total = 0
    for s in students:
        total += s.percentage()
    avg = total / len(students)
    return avg


print("\nClass Average:", class_average(students))