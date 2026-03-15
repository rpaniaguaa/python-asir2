'''
Create a Python function that takes an integer ( n ) as input and generates a dictionary 
containing pairs ( (i, i^2) ) for all integers ( i ) from 1 to ( n ) (inclusive). 
The function should then return this dictionary.
Example generate_square_dict(8)
'''
def generate_square_dict(num):
    dicc={}
    for i in range(1,num+1):    
        dicc[i]=pow(i,2)
    return dicc

num = int(input("Enter a number: "))

print(generate_square_dict(num))
