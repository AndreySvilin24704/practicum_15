#14
def numbers(x):
    """
    Prints the digits of a natural number in reverse using recursion
    
    Args:
        x (int): A natural number
        
    Returns:
        None
    """
    
    print(x % 10)         
    
    if x >= 10:            
        numbers(x // 10)


if __name__ == '__main__':
    x = int(input("ведите натуральное число"))
    numbers(x)
