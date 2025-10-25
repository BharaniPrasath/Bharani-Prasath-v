class oddnumber:
    def __init__(self):
        self.num=int(input("Enter a number : "))
    def print(self):
        res=[i*2+1 for i in range(self.num)]
        print(', '.join(map(str,res)))
odd=oddnumber()
odd.print()