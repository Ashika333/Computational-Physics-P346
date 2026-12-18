'''
NAME: ASHIKA UTHAMAN
ROLL.NO: 2311043
'''

import math
from My_Library import*
import matplotlib.pyplot as plt 

#### Question 1 ####
def dy_dx1(x,y):
    return (x+y)**2
def y1(x):
    return math.tan(x+((math.pi)/4))-x


x11,y11=RK4(dy_dx1,x0=0,y0=1,h=0.1,xn=(math.pi)/5)
print("x list",x11)
print("y list RK4, h=0.1",y11)
x13,y13=anal_yplot(y1,x0=0,xn=(math.pi)/5,h=0.1)
print("x list",x13)
print("y list from analytical, h=0.1",y13)

x21,y21=RK4(dy_dx1,x0=0,y0=1,h=0.25,xn=(math.pi)/5)
print("x list",x21)
print("y list RK4, h=0.25",y21)
x23,y23=anal_yplot(y1,x0=0,xn=(math.pi)/5,h=0.25)
print("x list",x23)
print("y list from analytical, h=0.25",y23)

x31,y31=RK4(dy_dx1,x0=0,y0=1,h=0.45,xn=(math.pi)/5)
print("x list",x31)
print("y list RK4, h=0.45",y31)
x33,y33=anal_yplot(y1,x0=0,xn=(math.pi)/5,h=0.45)
print("x list",x33)
print("y list from analytical, h=0.45",y33)

plt.figure()
plt.plot(x11, y11, marker='o', linestyle='', color='b',label='RK4 for h=0.1')
plt.plot(x13, y13, marker='*', linestyle='--', color='b',label='Analytical for h=0.1')
plt.plot(x21, y21, marker='o', linestyle='', color='g',label='RK4 for h=0.25')
plt.plot(x23, y23, marker='*', linestyle='--', color='g',label='Analytical for h=0.25')
plt.plot(x31, y31, marker='o', linestyle='', color='r',label='RK4 for h=0.45')
plt.plot(x33, y33, marker='*', linestyle='--', color='r',label='Analytical for h=0.45')

plt.title('QUESTION 1')
plt.xlabel('x values')
plt.ylabel('y values')
plt.legend()
plt.grid(True)
plt.savefig('assgn14_plot1')
plt.show()

###### QUESTION 2 ######
'''
def w(k,m):
    return math.sqrt(k/m)
print("w is", w(k=1,m=1))

def dx_dt(x,v,t):
    return v
def dv_dt(x,v,t,mu,w):
    # taking value of calculated w itself as arg
    return -mu*v - (w**2)*x


t,x,v=damped_SHO(dx_dt,dv_dt,dt=0.1,t0=0,tn=40,x0=1,v0=0,mu=0.15,w=1)
'''


def dx_dt(x,v,t):
    return v
def dv_dt(x,v,t):
    # taking value of calculated w itself as arg
    return -0.15*v - x
t,x,v=rk4_coupled(dx_dt,dv_dt,h=0.1,a=0,b=40,ya=1,za=0)

#E=[ (1/2)*(x[i]**2) + (1/2)*(v[i])**2), for i in range(len(x)) ]
E=[]
for i in range(len(x)):
    Ei= (1/2)*(x[i]**2) + (1/2)* (v[i]**2)
    E.append(Ei)
plt.figure()
plt.plot(x, v, marker='o', linestyle='-', color='b',label='X vs V')
plt.title('QUESTION 2 a')
plt.xlabel('x values')
plt.ylabel('v values')
plt.legend()
plt.grid(True)
plt.savefig('assgn14_plot2')
plt.show()
plt.figure()
plt.plot(t, E, marker='*', linestyle='--', color='g',label='E vs t')
plt.title('QUESTION 2 b')
plt.xlabel('t values')
plt.ylabel('E values')
plt.legend()
plt.grid(True)
plt.savefig('assgn14_plot3')
plt.show()
Plot(x, t , title='X vs time', xlabel='X', ylabel='Y',file_name='assgn14_plot4',label='x vs t')
Plot(v, t , title='v vs time', xlabel='X', ylabel='Y',file_name='assgn14_plot5',label='v vs t')

############ RESULT ##################################
'''
x list [0, 0.1, 0.2, 0.30000000000000004, 0.4, 0.5, 0.6]
y list RK4, h=0.1 [1, 1.1230489138367843, 1.308496167191276, 1.5957541602334353, 2.0648996869578835, 2.907820425151802, 4.7278968165905155]
x list [0, 0.1, 0.2, 0.30000000000000004, 0.4, 0.5, 0.6]
y list from analytical, h=0.1 [0.9999999999999999, 1.123048880449865, 1.3084976471214003, 1.595765122854009, 2.064962756722603, 2.9082234423358275, 4.7318552234587274]
x list [0, 0.25, 0.5]
y list RK4, h=0.25 [1, 1.43555804125693, 2.8972272051287176]
x list [0, 0.25, 0.5]
y list from analytical, h=0.25 [0.9999999999999999, 1.4357964171683395, 2.9082234423358275]
x list [0, 0.45]
y list RK4, h=0.45 [1, 2.3890595350788653]
x list [0, 0.45]
y list from analytical, h=0.45 [0.9999999999999999, 2.4188840280163877]
w is 1.0
'''






















    
