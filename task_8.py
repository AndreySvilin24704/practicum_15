#8
def fib(k):
    """
    Calculates the term of the Fibonacci sequence using recursion
    
    Args:
        k (int): The position in the Fibonacci sequence 
        
    Returns:
        int: The Fibonacci number
    """
    
    if k == 1:           
        return 0
    if k == 2:           
        return 1
    return fib(k - 1) + fib(k - 2)


if __name__ == '__main__':
    k = int(input("номер последовательности Фибоначчи: "))
    print(fib(k))