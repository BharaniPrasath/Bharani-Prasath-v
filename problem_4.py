class listed_dictionary:
    def print(self):
        numbers = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]
        number_count={}
        for i in range(1,10):
            count=0
            for num in numbers:
                if num%i==0:
                    count+=1
            number_count[i]=count
        print(number_count)

dict=listed_dictionary()
dict.print()