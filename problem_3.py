class oddonly:
    def __init__(self):
        self.num=int(input("Enter a number :"))
    
    def print(self):
        a=self.num
        if a%2==0:
            num=a-1
        else:
            num=a
        res=[i*2+1 for i in range(num)]
        print(', '.join(map(str,res)))

odd=oddonly()
odd.print()