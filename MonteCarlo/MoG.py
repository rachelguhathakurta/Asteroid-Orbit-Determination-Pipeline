import numpy as np
import math

tau1 = -0.17202648521795452
tau3 = 0.17202552101193946
r2_vec =[ 0.21321156187475016, -1.126743453662787, -0.4332117437394853 ]
r2dot_vec =[ 0.9292542014317857, 0.5610640031517184, 0.0390010162885388 ]
flag = 7 #some method of telling the function whether you want function




def dotProduct(v1,v2):
    sum = 0
    for i in range(len(v1)):
        sum += v2[i] * v1[i]
    return sum

#create needed variables
# r2 = np.sqrt(r2_vec[0]**2 + r2_vec[1]**2 + r2_vec[2]**2)
# mu = 1

# u= mu / r2**3
# z= dotProduct(r2_vec,r2dot_vec) / r2**2
# q= dotProduct(r2dot_vec,r2dot_vec) / r2**2 - u


#_________________________________________________________
# - 1 - find delta E
mu = 1

# FIND, "a"
r2 = np.linalg.norm(r2_vec)

a = ((2/r2) - dotProduct(r2dot_vec, r2dot_vec))**-1


# 2. +  CITY, "e"

cross = np.cross(r2_vec,r2dot_vec)

#get magnitude of r2 cross r2_dot

mag = np.linalg.norm(cross)


e = np.sqrt(1 - (((mag)**2) / a))


n = np.sqrt(mu)/ np.sqrt(a**3) #SI units



def functionf(num_,rsdot_,tau_):
    val = num_ - (1 - r2/a)*np.sin(num_) + (rsdot_/(n*a**2))*(1-np.cos(num_)) - n * tau_
    return val


def dervFunctionf(num,rsdot):
    val = 1 - (1 - r2/a)*np.cos(num) + (rsdot/(n*a**2))*np.sin(num)
    return val


def deltaE(tau, r2_vec, r2dot_vec):
   
    ntau = n * tau
    

    rsdot = dotProduct(r2_vec,r2dot_vec)
    #start the loop with
    
    sign = ((rsdot)/(n*a**2))*np.cos(ntau - rsdot/(n*a**2)) + (1-r2/a)*np.sin(ntau - rsdot/(n*a**2))
    if sign > 0:
        x0 = ntau + 0.85*e + rsdot/(n*a**2)
    else:
        x0 = ntau - 0.85*e + rsdot/(n*a**2)
    x0 = ntau

    x= x0 
    x_old = 1
    while np.abs(x- x_old) > 1e-12:
 
        #print("PRINTfd", dervFunctionf(x))
        xtemp = x
        x = x - functionf(x,rsdot,tau) / dervFunctionf(x,rsdot)
        x_old = xtemp
    return x


#_____________________________________________________________


#3rd-order series, or 4th order series




#functions for f and g



def fcalc(tau,r2_vec,r2dot_vec,flag):
    
    r2 = np.sqrt(r2_vec[0]**2 + r2_vec[1]**2 + r2_vec[2]**2)
    mu = 1
    u= mu / r2**3
    z= dotProduct(r2_vec,r2dot_vec) / r2**2
    q= dotProduct(r2dot_vec,r2dot_vec) / r2**2 - u

    r2 = np.sqrt(r2_vec[0]**2 + r2_vec[1]**2 + r2_vec[2]**2)
    if flag == 4:
        f = 1 - (1/2)*u*tau**2 + (1/2)*u*z*tau**3 + (1/24)*(3*u*q - 15*u*z**2 + u**2)*tau**4
    elif flag == 3:
        f = 1 - (1/2)*u*tau**2 + (1/2)*u*z*tau**3 
    else: 
        f = 1 - (a/r2)*(1- np.cos(deltaE(tau, r2_vec, r2dot_vec)))
    return(f)


def gcalc(tau,r2_vec,r2dot_vec,flag):
    r2 = np.sqrt(r2_vec[0]**2 + r2_vec[1]**2 + r2_vec[2]**2)
    mu = 1

    u= mu / r2**3
    z= dotProduct(r2_vec,r2dot_vec) / r2**2
    q= dotProduct(r2dot_vec,r2dot_vec) / r2**2 - u

    if flag == 4:
        g = tau - (1/6)*u*tau**3 + (1/4)*u*z*tau**4
    elif flag == 3:
        g = tau - (1/6)*u*tau**3 
    else:
        delE = deltaE(tau, r2_vec, r2dot_vec)
        g = tau + (1/n)*(np.sin(delE) - delE)
    return(g)

# f1 = fcalc(tau1,r2_vec,r2dot_vec,flag)
# f3 = fcalc(tau3,r2_vec,r2dot_vec,flag)
# g1 = gcalc(tau1,r2_vec,r2dot_vec,flag)
# g3 = gcalc(tau3,r2_vec,r2dot_vec,flag)






# print(deltaE(tau3, r2_vec, r2dot_vec))

