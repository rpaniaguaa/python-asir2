class InputOutStr:
    def __init__(self,string):
        self.string = ""
    def get_string(self):
        self.string = input("Introduce una cadena de texto")
    
    def print_string(self):
        return self.string.upper()


obj1 = InputOutStr()
obj1.get_string()
print(obj1.print_string())
