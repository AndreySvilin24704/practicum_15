#5
def mod_number(a, b):
    """
    Calculates the remainder of the division of a by b using recursion
    
    Args:
        a (int): Dividend
        b (int): Divisor
        
    Returns:
        int: The remainder of the division a % b
    """
    
    if a < b:           
        return a
    return mod_number(a - b, b)  


if __name__ == '__main__':
    a = int(input("делимое: "))
    b = int(input("делитель: "))
    print(mod_number(a, b))