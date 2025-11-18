#18
def simmetr(s, i, j):
    """
    Determines whether the substring of s from index i to index j is symmetric

    Args:
        s (str): The input string
        i (int): The starting index of the substring
        j (int): The ending index of the substring

    Returns:
        bool: True if the substring is symmetric otherwise False
    """

    def check(s, left, right):
        """
        Recursively checks whether s is symmetric.

        Args:
            s (str): The string being checked
            left (int): Current left index
            right (int): Current right index

        Returns:
            bool: True if substring is symmetric otherwise False.
        """
        if left >= right:           
            return True
        if s[left] != s[right]:     
            return False
        return check(s, left + 1, right - 1) 

    return check(s, i, j)


if __name__ == '__main__':
    s = input("Введите строку: ")
    i = int(input("Введите i: "))
    j = int(input("Введите j: "))
    print(simmetr(s, i, j))
