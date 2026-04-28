class destex:
    def __init__(self,name):
        self.name=name
        print("constructor called The ",name)
    def __def__(self):
        print("destructor called",self.name)
d1=destex("Ram")
del d1
