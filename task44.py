class AgeVerification:
    def set_age(self,age):
        self.age=age

        try:
            if self.age<0:
                print(' ValueError')

            elif self.age<18:
                print('UnderAgeError')

            elif self.age>100:
                print('InvalidAgeError')

            else:
                print('Valid age!')

        except Exception as e:
            print(e)

c=AgeVerification()
c.set_age(25)      

        
              