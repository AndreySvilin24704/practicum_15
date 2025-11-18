#2
def count(n):
    """
    Calculates the number of digits in a natural number using recursion.
    
    Args:
        n (int): A natural number
        
    Returns:
        int: The number of digits in n
    """
    
    if n < 10:
        return 1
    return 1 + count(n // 10)


if __name__ == '__main__':
    print(count(int(input())))