# INIT FUNCTION

# executes when object is created
# afule lekheni nalekheni automatically execute hunxa
# double dunder function
# self should be used everytime(self ko satta j name diyeni hunxa)
# it is used to access the variables present inside a class
# classma vako variables = attributes
'''class student:
    name="Hi"
    def __init__(self):                         # points to new objects being created=> s1
        print(self)
        print("Constructor is called")
s1=student()
print(s1)'''


'''# init with parameter:
class student:
    #DEFAULT CONSTRUCTOR
    def _init(self)    
        pass 

    #PARAMETERIZED CONSTRUCTOR

    def __init__(self, fullname,marks):                      
        self.name= fullname
        self.marks= marks
        print("Constructor is called")
s1=student("David",96)
print(s1.name, s1.marks)
# print(s1)                       #gives object location

s2= student("Harry",93)
print(s2.name, s2.marks)'''