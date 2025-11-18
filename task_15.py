#15
def ten_to_bin(x):
    """
    Converts a natural decimal number x to its binary representation
    
    Args:
        x (int): A natural number
        
    Returns:
        str: Binary representation
    """
    
    def convert(n):
        """
        Converts a decimal number n to binary
        
        Args:
            n (int): A natural number
            
        Returns:
            str: Binary representation of n
        """
        if n < 2:           
            return str(n)
        return convert(n // 2) + str(n % 2)  
    
    return convert(x)


if __name__ == '__main__':
    x = int(input("введите число: "))
    print(ten_to_bin(x))
