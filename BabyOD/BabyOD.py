import numpy as np
import math

r2= np.array([0.61080832, 0.24293337, - 0.05423979])

#convert to rectangular equatorial

E = 23.43829194#degrees
E = math.radians(E)
matrix = np.array([[1, 0,0],[0,np.cos(E),np.sin(E)], [0, -np.sin(E), np.cos(E)]])

r2 = np.matmul(matrix,r2)




r2_dot= np.array( [-0.90753098, -0.22522702, 0.14404739]) #gaussian units
#r2_dot= np.array([0.92996046, 0.54914095, 0.04136333])

#convert to rectangular equatorial

r2_dot = np.matmul(matrix,r2_dot)




t2 = 2459399.66766  #in julian date
#t2 = 2459037.74868
r = np.sqrt(r2[0]**2 + r2[1]**2 + r2[2]**2)

# 1. SEMI MAJOR AXIS, "a"

##dot product function##
def dotProduct(v1,v2):
    sum = 0
    for i in range(len(v1)):
        sum += v2[i] * v1[i]
    return sum



## find a ##
a = ((2/r) - dotProduct(r2_dot, r2_dot))**-1

print("a:",a)

## find mean motion "n" ##
sqrtMew = 0.017202098948 
n = sqrtMew / np.sqrt(a**3) #SI units



# 2. ECCENTRICITY, "e"

cross = np.cross(r2,r2_dot)

hx = cross[0]
hy = cross[1]
hz = cross[2]

#get magnitude of r2 cross r2_dot
mag = np.linalg.norm(cross)


e = np.sqrt(1 - (((mag)**2) / a))
print("e:", e)

# 3. INCLINATION "I"
I = math.acos(hz/mag)

I = math.degrees(I)
print("I:", I)

I = math.radians(I)
h = mag

sinΩ = hx / (h*np.sin(I))
cosΩ = -hy / (h*np.sin(I))


Ω = math.degrees(math.atan2(sinΩ, cosΩ)) 

if Ω < 0:
    Ω = Ω + 360


print("Ω:", Ω)


Ω = math.radians(Ω)
# 5. Longitude of the perihelion, "ω"
sinfPlusw = (r2[2]) / (r * np.sin(I))

cosfPlusw = (1/ math.cos(Ω)) * ((r2[0] / r) + np.cos(I)* sinfPlusw * np.sin(Ω)) 

fPlusw = math.atan2(sinfPlusw, cosfPlusw)




cosf = (1/e) * (((a*(1-e**2))/r) - 1)
sinf = (dotProduct(r2,r2_dot) * np.sqrt(a*(1-e**2)))/(e*r)
f = math.atan2(sinf, cosf)

w = np.degrees(fPlusw - f)


print("w:", w)

if f < 0:
    E = 360 - np.degrees(np.arccos((1/e)*(1 - (r/a))))
else:
    E = np.degrees(np.arccos((1/e)*(1 - (r/a))))




Mm = (E*np.pi/180 - e*np.sin(E*np.pi/180)) * 180 / np.pi
print("M: ", Mm)