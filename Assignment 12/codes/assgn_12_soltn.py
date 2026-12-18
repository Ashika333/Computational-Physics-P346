import numpy
from numpy.polynomial.legendre import leggauss
#roots, weights = leggauss(3)
#print(roots)
#print(weights)
import math
from My_Library import*

### QUESTION 1 ###
def f1(x):
    return x**2/(1+(x**4))

def f2(x):
    return math.sqrt(1+(x**4))
print("integral value from Gaussian Quadrature at N=14, gave precision to 9 decimal place")
print("Solution is:",gauss_quad(f1,14,-1,1))

### QUESTION 2 ###
print("integral value from Gaussian Quadrature at N=8, gave precision to 9 decimal place")
print("solution is",gauss_quad(f2,8,0,1))
print("integral value from Simpson method at N=24, gave precision to 9 decimal place")
print("solution is",simpson_int(f2,0,1,24))
       
################# RESULT ################
'''
integral value from Gaussian Quadrature at N=14, gave precision to 9 decimal place
Solution is: 0.48749549425855665
integral value from Gaussian Quadrature at N=8, gave precision to 9 decimal place
solution is 1.0894294131091897
integral value from Simpson method at N=24, gave precision to 9 decimal place
solution is 1.089429413076862
    
'''    





                
                
        
        
