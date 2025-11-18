#4
def sum_progress(a1, r, n):
    """
    Calculates the sum of the first n terms of an arithmetic progression using recursion
    
    Args:
        a1 (float): The first term of the progression
        r (float): The common difference between terms
        n (int): The number of terms to sum
        
    Returns:
        float: The sum of the first n terms of the arithmetic progression
    """
    
    if n == 1:            
        return a1
    return sum_progress(a1, r, n - 1) + (a1 + (n - 1) * r)


if __name__ == '__main__':
    a1 = float(input("первый член прогрессии: "))
    r = float(input("разность прогрессии: "))
    n = int(input("количество членов для суммы: "))
    print(sum_progress(a1, r, n))