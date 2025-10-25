class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def calculation(self,operation):
        match operation:
            case '+':
                print(f"Addition of a({self.a}) and b({self.b}) is {self.a+self.b}")
            case '-':
                print(f"Subtraction of a({self.a}) and b({self.b}) is {self.a-self.b}")
            case '*':
                print(f"multiplication of a({self.a}) and b({self.b}) is {self.a*self.b}")
            case '/':
                print(f"division of a({self.a}) and b({self.b}) is {self.a/self.b}")
            case _:
                print("Please input a valid operator [+ , - , * , /]")

cal=calculator(10,2)
cal.calculation('*')