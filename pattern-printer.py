class PatternPrinter():
    def __init__():
        pass
    
    straightline = lambda char, n : print(char * n)
    triangle = lambda char, n: [print(char * i) for i in range(1, n+1)]   
    pyramid = lambda char, n: [print(' ' * (n - i) + char * (2 * i - 1)) for i in range(1, n+1)]   
    diamond = lambda char, n: [print(' ' * (n-i-1) + char * (2*i+1)) for i in list(range(n)) + list(range(n-2, -1, -1))]   

PatternPrinter.straightline('*',10)
PatternPrinter.triangle('*', 10)
PatternPrinter.pyramid('*', 10)
PatternPrinter.diamond('*', 10)
