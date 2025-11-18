#9
def combin(n, k):
    """
    Calculates the C(n, k) using recursion
    
    Args:
        n (int): Total number of items
        k (int): Number of items to choose
        
    Returns:
        int: The number C(n, k)
    """
    
    if k == 0 or k == n:      
        return 1
    return combin(n - 1, k - 1) + combin(n - 1, k) 


if __name__ == '__main__':
    n = int(input("n: "))
    k = int(input("k: "))
    print(combin(n, k))