class myClass:

    __privateVar = 27

    def __priwMeth(self):
        print("I am inside class myClass")

    def Hello(self):
        print("Private variable value : " , myClass.__privateVar)


foo = myClass()
foo.Hello()
foo.__privMeth
