#17
def function1(x):
    """
    Determines whether a natural number is prime
    
    Args:
        x (int): A natural number
        
    Returns:
        int: 1 if x is prime otherwise 0
    """
    
    def is_prime(n, d):
        """
        Checks whether n has divisors starting from d
        
        Args:
            n (int): The number being tested for primality
            d (int): The current divisor being checked
            
        Returns:
            int: 1 if n is prime, otherwise 0.
        """
        
        if d * d > n:        
            return 1
        if n % d == 0:       
            return 0
        
        return is_prime(n, d + 1)

    if x < 2:               
        return 0
    
    return is_prime(x, 2)


if __name__ == '__main__':
    x = int(input("введите число: "))
    print(function1(x))
