


import doctest




class Clamp:



    """
    >>> cl = Clamp(0.0,1.0)
    >>> cl(-0.2), cl(2.0)
    (0.0, 1.0)

    """
    def __init__(self, low:float,high:float):
        if low > high:
            raise ValueError("low must a smaller value than high")
        self._low = float(low)
        self.high = float(high)
    
    def __call__(self, x:float) -> float:
        if x <self._low:
            return self._low
        if x > self.high:
            return self.high
        return float(x)
    



    

if __name__ == "__main__":
    doctest.testmod()