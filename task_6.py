#6
def degree5(n):
    """
    Calculates what power of 5 the natural number n is
    
    Args:
        n (int): A natural number
        
    Returns:
        int: The exponent k if n is a power of 5
    """
    
    if n == 1:          
        return 0
    if n % 5 != 0:       
        return -1
    result = degree5(n // 5)
    if result == -1:
        return -1
    return result + 1


if __name__ == '__main__':
    n = int(input("натуральное число : "))
    print(degree5(n))