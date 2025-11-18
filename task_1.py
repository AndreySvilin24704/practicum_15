#1
def pownum(a, n):
    """
    Calculates the power of a real number
    
    Args:
        a (float): Number raised to a power
        
        n (int): Power of a number
        
    Returns:
        float: Real power of a number
    """
    
    if n == 1:
        return a
    return a * pownum(a, n - 1)


if __name__ == '__main__':
    print(pownum(float(input()), int(input())))