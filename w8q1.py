def create(numbers): 
    result=[(num,num**2) for num in numbers] 
    print("List of tuples (number,square):",result) 
num_list=[1,2,3,4,5] 
create(num_list)