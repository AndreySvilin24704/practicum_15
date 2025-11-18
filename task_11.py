#11
def ind_maxlist(a, i=0):
    """
    Finds the index of the maximum element in a list of integers
    
    Args:
        a (list): A list of integers
        i (int): The current index being checked
        
    Returns:
        int: The index of the maximum element in the list
    """
    
    if i == len(a) - 1:
        return i
    
    max_rest_index = ind_maxlist(a, i + 1)
    return i if a[i] > a[max_rest_index] else max_rest_index


if __name__ == '__main__':
    a = list(map(int, input("Введите элементы списка").split()))
    print(ind_maxlist(a))
