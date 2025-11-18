#12
def search(a, x):
    """
    Determines whether the integer x is present in the list a
    
    Args:
        a (list): A list of integers
        x (int): The value to search for
        
    Returns:
        int: 1 if x is found in the list or 0
    """
    
    if len(a) == 0:           
        return 0
    if a[0] == x:             
        return 1
    return search(a[1:], x)   


if __name__ == '__main__':
    a = list(map(int, input("ведите элементы списка через пробел").split()))
    x = int(input("Введите число"))
    print(search(a, x))