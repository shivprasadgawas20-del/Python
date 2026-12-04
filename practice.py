class Average:
    def __init__(self,numbers,length):
        self.numbers = numbers
        self.length = length

    def calculate_average(self):
        print("Average:", sum(self.numbers) / (self.length))

cal = Average([1, 2, 3, 4, 5], 5)
cal.calculate_average()
