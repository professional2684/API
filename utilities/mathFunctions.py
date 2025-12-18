def isPrime(value):
    """Check if the number is prime.
    Args:
        value (int): The number to check.
    Returns:
        bool: True is the number is prime, else False.
    """
    if type(value) is not int or value <= 1:
        return False
    
    for itr in range(2, int(value**0.5) + 1):
        if value % itr == 0:
            return False
    return True