'''
NAME: ASHIKA UTHAMAN
ROLL NO. 2311043
'''

import math
from My_Library import*
import matplotlib.pyplot as plt

######## QUESTION 1 ############
'''
def rk4_coupled(dy_dx,dz_dx,h,a,b,ya,za):
    #this coupled be 2nd order deriv. of y w.r.to x
    #a,b interval of variable w.r to whom taking derivatives, let it be a<=x<=b
    #if dy_dx=z ==> za=z(a)
    x=a
    y=ya
    z=za
    lx=[a]
    ly=[ya]
    lz=[za]
    while x+h<=b:
        k1y=h*dy_dx(y,z,x)
        k1z=h*dz_dx(y,z,x)
        k2y=h*dy_dx(y + k1y/2,z + k1z/2,x+ h/2)
        k2z=h*dz_dx(y + k1y/2,z + k1z/2,x+ h/2)
        k3y=h*dy_dx(y + k2y/2,z + k2z/2,x+ h/2)
        k3z=h*dz_dx(y + k2y/2,z + k2z/2,x+ h/2)
        k4y=h*dy_dx(y + k3y,z + k3z,x +h)
        k4z=h*dz_dx(y+k3y,z+k3z,x+h)
        y=y+ (k1y + 2*k2y + 2*k3y + k4y)/6
        z=z + (k1z + 2*k2z + 2*k3z + k4z)/6
        x=x + h
        lx.append(x)
        ly.append(y)
        lz.append(z)
    return lx,ly,lz
'''

def dT_dx(T,z,x):#z=dT_dx 
    return z
def dz_dx(T,z,x):
    return 0.01*(T-20)

#x=[0,10],T0=40, T(at x=10)=200
#in my problem a=0,b=10,ya=40,yb=200


'''
####### trial done with testing za values, so as to find zh and zl  #########
lx1,ly1,lz1=rk4_coupled(dT_dx,dz_dx,h=0.1,a=0,b=10,ya=40,za=15)
lx2,ly2,lz2=rk4_coupled(dT_dx,dz_dx,h=0.1,a=0,b=10,ya=40,za=1)
print(ly1[-1])
print(ly2[-1])
####################################################
'''

'''
def bound_val(dy_dx,dz_dx,a,b,h,ya,yb,zh,zl):
    #initial guess z1 and z2 are initial guesses 
    lx1,ly1,lz1=rk4_coupled(dy_dx,dz_dx,h,a,b,ya,zh)
    if ly1[-1]<yb:
        return "choose good initial guess, this is not grater than y(b)"
    lx2,ly2,lz2=rk4_coupled(dy_dx,dz_dx,h,a,b,ya,zl)
    if ly2[-1]>yb:
        return "choose a good second guess, this is not less than y(b)"
    yzh=ly1[-1]
    yzl=ly2[-1]
    
    zi=zl+ ((zh-zl)/(yzh-yzl))*(yb-yzl)
    lxf,lyf,lzf=rk4_coupled(dy_dx,dz_dx,h,a,b,ya,zi)
    return lxf,lyf,lzf
'''

lx,lT,lz=bound_val(dT_dx,dz_dx,a=0,b=10,h=0.1,ya=40,yb=200,zh=15,zl=1)
print("temp at x=10 after running bound_val fnctn:",lT[-1])


###for plotting###
lx1,ly1,lz1=rk4_coupled(dT_dx,dz_dx,h=0.1,a=0,b=10,ya=40,za=15)
lx2,ly2,lz2=rk4_coupled(dT_dx,dz_dx,h=0.1,a=0,b=10,ya=40,za=1)
plt.figure()
plt.plot(lx1,ly1,marker='*', linestyle='', color='g',label='')
plt.plot(lx2,ly2,marker='*', linestyle='', color='b',label='')
plt.plot(lx,lT,marker='*', linestyle='', color='r',label='')

plt.title('Shooting method')
plt.xlabel('x values')
plt.ylabel('Temperature(T)')
plt.grid(True)

plt.savefig('assgn_15_plot1')
plt.show()

k=100
n=0
for i in range(len(lT)):
    if 99<lT[i]<101:
        print("indx to find temp=100",n)
        break
    else:
        n+=1
#print(n)
print("x value at which temp is 100 is:",lx[n])

#########Question 2 #########

#forming g as a list
'''
g=[]
x_list=[]
x=0
while x<=2.001:
    if x-0.001<1<x+0.001:
        g.append(300)
    else:
        g.append(0)
    x_list.append(x)
    x=x+0.1
'''
def g(x):
    if abs(x-1)<10**(-4):
        return 300
    else:
        return 0
'''
print("list of x values in the given range 0 to 2:",x_list)
print("for time=0,g(xi) is:",g)
'''
'''
def partial_diff_heat(g,hx,ht,t0,tn,x0,xl):
    # g:=g(x)=at t=0, i.e u(x,0)
    # t0=initial time
    #x0 to xl is the rod length position
    #hx=0.1,ArithmeticError ht=0.004 ==> alpha=0.4
    #tn=last time we r considering
    #alpha <=0.5 always
    x = []
    N = int((xl-x0)/hx)
    for i in range(N+1):
        x.append(x0+i*hx)
        
    alpha=ht/(hx**2)
    vj=[[0] for j in range(len(x))]
    for i in range(len(x)):
        vj[i][0]=g(x[i])
    A=[[0 for j in range(len(x))] for i in range(len(x))]
    for i in range(len(x)):
        for j in range(len(x)):
            if j==(i-1) or j==(i+1):
                A[i][j]=alpha
            if j==i:
                A[i][j]=1 - 2*alpha
    
    t=t0
    time=[t0]
    v=[vj] #list of all the vj matrix
    while t+ht<=tn:
        t=t+ht
        vj=matrix_mul(A,vj)
        time.append(t)
        v.append(vj)

    return x,time,v
'''

x_list,time,v=partial_diff_heat(g,hx=0.1,ht=0.002,t0=0,tn=2,x0=0,xl=2)

print("no.of time values we have considered",len(time))
       
l=[0,10,20,50,100,150,200,300,400,499]
t=[]

vt=[]
k=0
for i in range(500):
    if i==l[k]:
        t.append(time[i])
        vt.append(v[i])
        k=k+1
print("ploting times are t=:",t)        
#print(t)
plt.figure()
for k in range(len(t)):
    plt.plot(x_list,[vt[k][i][0] for i in range(len(x_list))], marker='.', linestyle='-', color='g',label='')
plt.title('graph at different times in t')
plt.xlabel('x values')
plt.ylabel('temperature')
plt.grid(True)

plt.savefig('assgn_15_plot2')
plt.show()
       
        
        
########### RESULT ###################
'''
temp at x=10 after running bound_val fnctn: 199.99999999999991
indx to find temp=100 44
x value at which temp is 100 is: 4.4
list of x values in the given range 0 to 2: [0, 0.1, 0.2, 0.30000000000000004, 0.4, 0.5, 0.6, 0.7, 0.7999999999999999, 0.8999999999999999, 0.9999999999999999, 1.0999999999999999,
1.2, 1.3, 1.4000000000000001, 1.5000000000000002, 1.6000000000000003, 1.7000000000000004, 1.8000000000000005, 1.9000000000000006, 2.0000000000000004]
for time=0,g(xi) is: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 300, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
no.of time values we have considered 500001
ploting times are t=: [0, 4e-05, 8.000000000000002e-05, 0.00019999999999999982, 0.00039999999999999926, 0.0005999999999999988, 0.0007999999999999982, 0.0012000000000000031,
0.0016000000000000129, 0.0019960000000000225]


'''    

########## please notice ##############
'''
The graph I uploaded in the mail was for l=[10,20,50,100,150,200,300,400,499] and hence ploting times are t=: [0.04000000000000001, 0.08000000000000004, 0.20000000000000015,
0.4000000000000003, 0.6000000000000004, 0.8000000000000006, 1.2000000000000008, 1.6000000000000012, 1.9960000000000016]

And here I am uploading it for l=[0,10,20,50,100,150,200,300,400,499], thus i am obtaining more narrower.and the corresponding plotting times were put in the result.
In google classroom the temperature vs time graph that i uploaded is for l=[0,10,20,50,100,150,200,300,400,499] used in the code.

'''











        
        
        
    
