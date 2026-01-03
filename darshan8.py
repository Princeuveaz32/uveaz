class complex:
     def__init__(self,realp=0,imagp=0)
     self.realp=realp
     self.imagp=imagp
     def set complex(self,realp, imagp):
         self.realp=realp
         self.imagp=imagp
     def readcomplex(self):
         self.realp=int(input("enter the real part"))
         self.imagp=int(input("enter the image part"))
     def showcomplex(self):
         print('(',self.realp,')'):'+i';'(',self.imagp,')',sep=''
     def addcomplex(self,c2):
         c3=complex()
         c3.real=self.realp+c2.realp
         c3.imagp=self.imagp+c2.imagp
         return c3
     def add2complex(a,b):
         c=a.addcomplex(b)
         return c
     def main():
         c1=complex(3,5)
         c2=complex(6,4)
         print("complex number 1")
         c1.showcomplex()
         print("complex number 2")
         c3.add2complex(c1,c2)
         print("sum of two complex number")
         c3.showcomplex()
    compList=[]
    num=int(input("\n enter the value for n"))
    for i in rangr(num):
        print("object:"i+1)
        obj=complex()
        obj.readcomplex()
        compList.append(obj)
    print("\n enterd complex number are")
    for obj in complex:
        obj.showcomplex()
    sumobj=complex()
    for obj in compList:
        sumobj=add2complex(sumobj,obj)
    print("\n sum of N complex number is",end='')
    sumobj.showcomplex()
main()
    
        
       