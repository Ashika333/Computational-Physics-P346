'''
NAME: ASHIKA UTHAMAN
ROLL.NO.2311043
'''

import math
import matplotlib.pyplot as plt
from My_Library import*

def f1(x):
    return 1/x
def f3(x):
    return x*math.cos(x)

print("simpson value,f1:", simpson_int(f1,1,2,20))
print("midpoint value,f1:",midpoint_int(f1,1,2,289))
print("simpson value,f3:", simpson_int(f3,0,1.57,22))
print("midpoint value,f3:",midpoint_int(f3,0,1.57,610))

## Question 2 ##
def f2(x):
    return (math.sin(x))**2
      
        
print("monte carlo soltn F-N,sigma_f ", Monte_carlo(f2,-1,1,35000))
#print(Monte_carlo(f2,-1,1,35000)[0])
'''
n=1000
N_list=[]#N values in x axis
F_list=[]# in y axis
for i in range(1,n):
    if i%10==0:
        N_list.append(i)
#print(len(N_list))
#print(N_list[-1])
for k in N_list:
    Fn=Monte_carlo(f2,-1,1,k)[0]
    F_list.append(Fn)
print(len(F_list))

print(Plot(N_list, F_list , title='Sample Plot', xlabel='N', ylabel='F_N',file_name='sample_plot.png'))
'''
'''
plt.plot(N_list, F_list, marker='o', linestyle='', color='b',label='')
plt.title(title)
plt.xlabel(xlabel)
plt.ylabel(ylabel)
plt.grid(True)  
#plt.savefig(file_name)
plt.show()
'''
############## result #########
'''
simpson value,f1: 0.6931473746651161
midpoint value,f1: 0.6931468064035278
simpson value,f3: 0.5709161985513912
midpoint value,f3: 0.5708107460813177
monte carlo soltn F-N,sigma_f  [0.545552659860008, 0.22288919005725782]
'''









    
    
