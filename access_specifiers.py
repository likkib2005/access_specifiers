#public 
class Student:
    def __init__(self,name,age,rollno,branch):
        self.name=name      #public instance variable
        self.age=age         #public instance variable
        self._rollno=rollno   #protected instance vaiable
        self.__branch=branch  #private instance variable
    def display(self):
        return f"I am {self.name} and my age is {self.age} and my rollno is {self._rollno}"
    def _show(self):
        print("I am protected method")
    def get_branch(self):        #getter for private variable
        return self.__branch
class Branch(Student):
    pass
s1=Student("Likhitha",20,3004,"ai&Ds")
b1=Branch("Rithik",10,3002,"cse")
print(s1.display())
print(b1.display())
b1._show() #protected method
print(s1.get_branch())   



class Student:
    def __init__(self,name,rollno,age):
        self.name=name
        self._rollno=rollno #protected instance variable
        self.__age=age      #private instance variable
    def __display(self): #privatemethod 
        print(f"Hi my name is {self.name} my age is {self.__age} and my rollno is {self._rollno}")
    def displayPrivateData(self):
        self.__display()
s1=Student("likhitha",23,20)
s1.displayPrivateData()
        

class Student:
    def __init__(self, name, rollno, age):
        self.name = name
        self._rollno = rollno     # protected
        self.__age = age          # private
    def __display(self):         # private method
        print(f"Hi my name is {self.name} my age is {self.__age} and my rollno is {self._rollno}")
    def displayPrivateData(self):  # public method
        self.__display()
s1 = Student("likhitha", 23, 20)
print(dir(s1))                   # shows mangled names
print(s1._Student__age)          # ✅ access via name mangling
s1.displayPrivateData()          # ✅ recommended way
