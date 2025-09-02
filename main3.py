#crear a name of an employee and print it
class Employee:
    #constructor
    def __init__(self):
        print("Employee Created:")
    #destructor
    def __del__(self):
        print("Employee Deleted:")
    #create a method to create an object
def create_employee():
        print("Creating the employee class.....")
        emp = Employee()
        print("Function ends.......")
        return emp
#execute the function
emp=create_employee()
#delete the object
#del emp
# print("Program ends.......")