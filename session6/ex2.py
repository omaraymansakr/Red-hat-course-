class player:
    def __init__(self,name,score):
        self.name =name
        self.score = score
#s= player('omar','100')
#print(s.name,s.score)  
class playerR(player):
    def __init__(self, name, score,rank):
        super().__init__(name, score,)
        self.rank = rank
p= playerR('omar','100','gold')
print(p.rank,p.score,p.name)        