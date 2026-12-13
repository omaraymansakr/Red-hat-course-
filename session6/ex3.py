class Family:
    def __init__(self, children):
        self.children = children
    def __lt__(self, other):
        return self.children < other.children
    def __eq__(self, other):
        return self.children == other.children
    def __gt__(self, other):
        return self.children > other.children
fam1 = Family(2)
fam2 = Family(4)
print(fam1 < fam2)
print(fam1 == fam2)
print(fam1 > fam2)