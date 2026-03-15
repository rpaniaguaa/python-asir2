
def convert_to_int(numeros):
    arr = []
    for num in numeros.split():
        arr.append(int(num))
    return arr

def count_greatest(separated_nums,num_lower):
    counter = 0
    for num in separated_nums:
        if num > num_lower:
            counter+=1
    return counter

def get_greatest_nums(separated_nums, num_lower):
    greatest_nums = []
    for num in separated_nums:
        if num > num_lower:
            greatest_nums.append(num)

    return greatest_nums

if __name__ == '__main__':
    numeros = input()
    separated_nums = convert_to_int(numeros)
    num_lower = int(input())

    print(count_greatest(separated_nums, num_lower))

    greatest_nums = get_greatest_nums(separated_nums,num_lower)
    print(greatest_nums)
    
        
    


