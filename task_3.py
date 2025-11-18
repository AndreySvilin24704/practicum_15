#3
def progress(a1, r, n):
    """
    Calculates the term of an arithmetic progression using recursion.
    
    Args:
        a1 (float): The first term of the progression
        r (float): The common difference between terms
        n (int): The term number
        
    Returns:
        float: The term of the arithmetic progression
    """
    
    if n == 1:
        return a1
    return r + progress(a1, r, n - 1)


if __name__ == '__main__':
    print(progress(float(input()), float(input()), int(input())))