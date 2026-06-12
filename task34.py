class father:
    def property(self):
        print('i am part of family')

    def business(self):
        print('i have family business')

class son(father):
    def study(self):
        print('i am pursuving btech')

class doughter(father):
    def dance(self):
        print('my hobby is dance')

class grandChild(son,doughter):
    def gaming(self):
        print('i love game')

g=grandChild()
g.property()
g.study()
g.business()
g.dance()
g.gaming()
