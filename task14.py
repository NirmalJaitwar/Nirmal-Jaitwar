class employee:
    __salary=50000

    def increment(self):
        new_salary=self.__salary+10000
        print(f'after increse salary:{new_salary}')

    def deduct(self):
        new_salary=self.__salary-5000
        print(f'after deduc salary:{new_salary}')


    def get_sallary(self):
        
        print(f'get salary:{self.__salary}')



e=employee()
e.increment()
e.deduct()
e.get_sallary()