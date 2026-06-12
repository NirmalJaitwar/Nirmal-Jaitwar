class loginSystem:
    
    __password = 'python@123'
    __attempts = 3

    def login(self):

        try:

            while self.__attempts>0:

                password=input('enter your possword')
                
                if password==self.__password:
                    print('login successfully')
                    break

                else:
                    self.__attempts-=1
                    print('Wrong password,try again')

            if self.__attempts == 0:
                print("Account Locked")

        except Exception as e:
            print(e)


            

c=loginSystem()
c.login()

    
