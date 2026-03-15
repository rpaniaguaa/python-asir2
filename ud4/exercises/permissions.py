class Permissions:
    def __init__(self,read,write,execute):
        self.read = read
        self.write = write
        self.execute = execute
    
    def enable(self,permission):
        match permission:
            case 'r':
                self.read = True
            case 'w':
                self.write = True
            case 'x':
                self.execute = True
            case _:
                print(f"Error: Non valid permission")

    def disable(self,permission):
        match permission:
            case 'r':
                self.read = False
            case 'w':
                self.write = False
            case 'x':
                self.execute = False
            case _:
                print(f"Error: Non valid permission")
    
    def toggle(self,permission):
        match permission:
            case 'r':
                self.read = not self.read

            case 'w':
                self.write = not self.write

            case 'x':
                self.execute = not self.execute 

            case _:
                print(f"Error: Non valid permission")
    
    def has(self,permission):
        match permission:
            case 'r':
                return self.read
            case 'w':
                return self.write
            case 'x':
                return self.execute
            case _:
                print(f"Error: Non valid permission")
    
    def __eq__(self, other):
        return self.read == other.read and self.write == other.write and self.execute == other.execute

    def __or__(self, other):
        r=(self.read or other.read)
        w=(self.write or other.write)
        x=(self.execute or other.execute)

        p_tmp = Permissions(r,w,x)
        return p_tmp
 
    def __and__(self, other):
        r=(self.read and other.read)
        w=(self.write and other.write)
        x=(self.execute and other.execute)

        p_tmp = Permissions(r,w,x)
        return p_tmp

    def __str__(self):
        return f"{"r" if self.read else "-"}{"w" if self.write else "-"}{"x" if self.execute else "-"}"
    

p1 = Permissions(read=True, write=False, execute=True)
p2 = Permissions(read=True, write=True, execute=False)
print(p1)
print(p2)
print(p1 == p2)
print(p1 | p2)
print(p1 & p2)