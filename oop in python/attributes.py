# Types:
#class attribute   => useful for same data (like college name is same for all students)

#object attribute  => useful for diff data(like students name. Used with self parameter self.name)
# if object attr ra class attr ko name same xa vane OBJ ATTRIBUTE GETS HIGHER PRIORITY

class student:
    name= "Hi"
    def __init__(self,name,marks):
        self.name= name
        self.marks= marks
        print("Constructor called")

s1= student("Ram",19 )
print(s1.name, s1.marks)

