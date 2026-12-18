'''
NAME: ASHIKA UTHAMAN
ROLL No. : 2311043
'''

import math
from My_Library import*

## QUESTION 1 ##
def f1(x):
    return 1/x
def f2(x):
    return x*math.cos(x)
def f3(x):
    return x*math.atan(x)


for N in [4,8,15,20]:        
    print("fnctn f1, for the N=",N ,"midpoint ans is",midpoint_int(f1,1,2,N))
    print("fnctn f1, for the N=",N ,"Trapezoidal ans is",Trapezoidal_int(f1,1,2,N))

for N in [4,8,15,20]:        
    print("fnctn f2, for the N=",N ,"midpoint ans is",midpoint_int(f2,0,math.pi/2,N))
    print("fnctn f2, for the N=",N ,"Trapezoidal ans is",Trapezoidal_int(f2,0,math.pi/2,N))

for N in [4,8,15,20]:        
    print("fnctn f3, for the N=",N ,"midpoint ans is",midpoint_int(f3,0,1,N))
    print("fnctn f3, for the N=",N ,"Trapezoidal ans is",Trapezoidal_int(f3,0,1,N))

################ RESULT ################
'''
Method       functn           N=4                N=8                   N=15                 N=20             Actual soltn
                                                                                                         
Midpoint     f1       0.6912198912198912   0.6926605540432034   0.6930084263712958   0.6930690982255869
                                                                                                             069314718
Trapezoidal  f1       0.6970238095238095   0.6941218503718504   0.6934248043580646   0.6933033817926941

Midpoint     f2       0.5874479167573121   0.574934273382131    0.5719716590967574   0.5714572867152206
                                                                                                             0.5707963267948966
Trapezoidal  f2       0.5376071275673585   0.5625275221623354   0.5684462350385163   0.569474588169518

Midpoint     f3       0.2820460493571144   0.2845610193056679   0.28516010270349235  0.2852642601614453
                                                                                                             0.2853981633974483
Trapezoidal  f3       0.2920983458939516   0.28707219762553304  0.28587426421741274  0.285665963360493 

'''
############################################
