#creating a class
class IOString():
    #constructor
    def __init__(self):
        #set default value of the string
        self.string = ""
    #method to get input from user
    def get_string(self):
        self.string = input("Enter a string: ")
    #method to convert the word to CAPS
    def CAPS(self):
        print("CAPITALIZED:", self.string.upper())
    #method to print the string
ob = IOString()
ob.get_string()
ob.CAPS()