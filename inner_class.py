class Person:
    def __init__(self,name,dd,mm,yyyy):
        self.name=name
        print("person  object created")
        self.dob=self.Dob(dd,mm,yyyy)
    def info(self):
        print('name:',self.name)
        self.dob.disply()

    class Dob:
        def __init__(self,dd,mm,yyyy):
            self.day=dd
            self.month=mm
            self.year=yyyy
            print("dob object created")
        def disply(self):
            print("The person's Date of birth is : {}/{}/{}".format(self.day,self.month,self.year))


p=Person("durga",2,5,1990)
p.info()
###p.Dob.disply()