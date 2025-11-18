#10
def maxlist(a):
    """
    Finds the maximum element in a list of integers using recursion.
    
    Args:
        a (list): A list of integers
        
    Returns:
        int: The maximum element in the list
    """
    
    if len(a) == 1:      
        return a[0]
    current_max = maxlist(a[:-1])   
    return current_max if current_max > a[-1] else a[-1]


if __name__ == '__main__':
    a = list(map(int, input("ведите элементы списка через пробел").split()))
    print(maxlist(a))