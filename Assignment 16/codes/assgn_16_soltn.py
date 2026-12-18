'''
NAME: ASHIKA UTHAMAN
ROLL.NO: 2311043
'''

import math
from My_Library import*
########QUESTION ############
            
x_list=[2,3,5,8,12]
y_list=[10,15,25,40,60]
print("Best estimate for y(6.7) is:",lagrange_poly(x_list,y_list,6.7))


########## QUESTION 2 ############
    
x_list=[2.5,3.5,5,6,7.5,10,12.5,15,17.5,20.5]
y_list=[13,11,8.5,8.2,7,6.2,5.2,4.8,4.6,4.3]
n=len(x_list)
sig_list=[1 for i in range(n)]

print("a,b,r**2 value for y=a*(x**b) is:",power_law(x_list,y_list,sig_list))
print("a,b,r**2 value for y=a*exp(-bx) is:",exponential(x_list,y_list,sig_list))

a1,b1,r_1=power_law(x_list,y_list,sig_list)
a2,b2,r_2=exponential(x_list,y_list,sig_list)

if r_1>r_2:
    print("Power law gives better fit with r**2 value=",r_1)
else:
    print("Exponential gives better fit with r**2 value=",r_2)

 
################# RESULT ###########
'''
Best estimate for y(6.7) is: 33.5
a,b,r**2 value for y=a*(x**b) is: (21.046352159550004, -0.53740930145056, 0.7750435352872259)
a,b,r**2 value for y=a*exp(-bx) is: (12.21299282456827, 0.05845553447818332, 0.5762426888065756)
Power law gives better fit with r**2 value= 0.7750435352872259
'''









































    
    
    
