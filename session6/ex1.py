class person():
    def __init__(self,name,age,gender):
        self.name = name 
        self.age = age
        self.gender = gender
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,val):
       self._name = val

s= person('omar','19','male')
#s.name = "o"
#s.age="17"
print(s.name,s.age)