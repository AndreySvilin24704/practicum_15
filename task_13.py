#13
def odd_list(a, n):
    """
    Returns a list of even integers from the given list using recursion
    
    Args:
        a (list): A list of integers
        n (int): Number of elements in the list 
    Returns:
        list: A list containing only even integers from a
    """
    
    if n == 0:                    
        return []
    
    rest = odd_list(a, n - 1)     
    
    
    if a[n - 1] % 2 == 0:
        return rest + [a[n - 1]]
    else:
        return rest              


if __name__ == '__main__':
    a = list(map(int, input("ведите элементы списка через пробел").split()))
    print(odd_list(a, len(a)))
