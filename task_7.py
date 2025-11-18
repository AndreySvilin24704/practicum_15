#7
def nod(a, b):
    """
    Calculates the greatest common divisor of two natural numbers using recursion
    
    Args:
        a (int): First natural number
        b (int): Second natural number
        
    Returns:
        int: The greatest common divisor of a and b.
    """
    
    if b == 0:          
        return a
    return nod(b, a % b)  


if __name__ == '__main__':
    a = int(input("Введите число: "))
    b = int(input("Введите число: "))
    print(nod(a, b))