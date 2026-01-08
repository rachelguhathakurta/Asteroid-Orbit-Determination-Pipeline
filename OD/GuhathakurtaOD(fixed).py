from MoG import *
import pandas as pd
import numpy as np



file = open("1998SG36.txt", 'r')
elements = file.read().split('\n')
smallerElements = []
for s in elements:
    smallerElements.append(s.split(' '))
option = input("type [4] [3] or [any other number]")

# inputs
year = []
month = []
day = []
time = []
RA = []
DEC = []

Rx = []
Ry = []
Rz = []



# populate input lists


for fileLength in range(len(elements)):
    year.append(smallerElements[fileLength][0])

for fileLength in range(len(elements)):
    month.append(smallerElements[fileLength][1])

for fileLength in range(len(elements)):
    day.append(smallerElements[fileLength][2])

for fileLength in range(len(elements)):
    time.append(smallerElements[fileLength][3])

for fileLength in range(len(elements)):
    RA.append(smallerElements[fileLength][4])

for fileLength in range(len(elements)):
    DEC.append(smallerElements[fileLength][5])

for fileLength in range(len(elements)):
    Rx.append(float(smallerElements[fileLength][6]))

for fileLength in range(len(elements)):
    Ry.append(float(smallerElements[fileLength][7]))

for fileLength in range(len(elements)):
    Rz.append(float(smallerElements[fileLength][8]))



def colonBeGone(listName):
    for j in range (len(listName)):
        number = listName[j].replace(':', '')
        listName[j] = number

#remove colons
colonBeGone(time)
colonBeGone(RA)
colonBeGone(DEC)

# convert RA and DEC to 
for k in range(len(RA)):
    hourToDeg = float(RA[k][0:2])
    #print(hourToDeg)
    minToDeg = float(RA[k][2:4]) /60 
    #print(minToDeg)
    secToDeg = float(RA[k][4:9]) /3600 
    print(secToDeg)
    allDegrees = (hourToDeg + minToDeg + secToDeg)*15
    RA[k]= allDegrees 


for i in range(len(DEC)):
    if DEC[i][0] != '-':
        degrees = float(DEC[i][0:2]) 
        minToDeg = float(DEC[i][2:4]) /60 
        secToDeg = float(DEC[i][4:9]) /3600 
        allDegrees = degrees + minToDeg + secToDeg
        DEC[i]= allDegrees
    else:
        degrees = np.abs(float(DEC[i][0:3]))
        minToDeg = float(DEC[i][3:5]) /60 
        secToDeg = float(DEC[i][5:10]) /3600 
        allDegrees = degrees + minToDeg + secToDeg
        DEC[i]= -allDegrees


hour = []
minute = []
second = []





for k in range(len(time)):
    #tens place of time
    hourtens = int(time[k][0])        #the if elses makes sure that the hours,minutes,seconds do not start with a 0
    minutetens = int(time[k][3])
    secondtens = int(time[k][5])
    if hourtens != 0:  
        hour.append(int(time[k][0:2]))
    else:
        hour.append(int(time[k][1:2]))

    if minutetens != 0:
        minute.append(int(time[k][2:4]))
    else:
        minute.append(int(time[k][3:4]))

    if secondtens != 0:
        second.append(int(time[k][4:6])) 
    else:   
        second.append(int(time[k][5:6]))





#create years and months and days to int 

for i in range(len(year)):
    year[i] = int(year[i])

for i in range(len(month)):
    month[i] = int(month[i])

for i in range(len(day)):
    day[i] = int(day[i])


#create timestamp (from geeksforgeeks)
# THESE ARE MY t1, t2, t3 

t1 = pd.Timestamp(year = year[0], month = month[0], day = day[0], hour = hour[0], minute = minute[0], second = second[0], tz = 'UTC') 
print(t1)
t1 = t1.to_julian_date()
t2 = pd.Timestamp(year = year[1], month = month[1], day = day[1], hour = hour[1], minute = minute[1], second = second[1], tz = 'UTC') 
print(t2)
t2 = t2.to_julian_date()
t3 = pd.Timestamp(year = year[2], month = month[2], day = day[2], hour = hour[2], minute = minute[2], second = second[2], tz = 'UTC')
print(t3) 
t3 = t3.to_julian_date()

RA = np.radians(RA)
DEC = np.radians(DEC)
phat1 = [np.cos(RA[0])*np.cos(DEC[0]), np.sin(RA[0])*np.cos(DEC[0]),np.sin(DEC[0])]
phat2 = [np.cos(RA[1])*np.cos(DEC[1]), np.sin(RA[1])*np.cos(DEC[1]),np.sin(DEC[1])]
phat3 = [np.cos(RA[2])*np.cos(DEC[2]), np.sin(RA[2])*np.cos(DEC[2]),np.sin(DEC[2])]



#converting to p hats ecliptic
#####
E = 23.43829194#degrees
E = np.radians(E)
matrix = np.array([[1, 0,0],[0,np.cos(E),np.sin(E)], [0, -np.sin(E), np.cos(E)]])

phat1 = np.matmul(matrix,phat1)
phat2 = np.matmul(matrix,phat2)
phat3 = np.matmul(matrix,phat3)

####

k = 0.0172020989484
Tau1 = k * (t1 - t2)
Tau3 = k * (t3 - t2)
Tau = k * (t3 - t1)



#Turn my R values into a vector R1, R2, R3
R1 = [Rx[0], Ry[0], Rz[0]]
R2 = [Rx[1], Ry[1], Rz[1]]
R3 = [Rx[2], Ry[2], Rz[2]]

#converting to ecliptic

R1 = np.matmul(matrix,R1)
R2 = np.matmul(matrix,R2)
R3 = np.matmul(matrix,R3)


#Using Keplers second law to approximate r2_vec and r2dot_vec

c1 = Tau3/Tau
c3 = -Tau1/Tau
c2= -1

D0 = dotProduct(phat1, np.cross(phat2, phat3))

D11 = dotProduct(np.cross(R1, phat2), phat3)
D12 = dotProduct(np.cross(R2, phat2), phat3)
D13 = dotProduct(np.cross(R3, phat2), phat3)

D21 = dotProduct(np.cross(phat1, R1), phat3)
D22 = dotProduct(np.cross(phat1, R2), phat3)
D23 = dotProduct(np.cross(phat1, R3), phat3)

D31 = dotProduct(phat1, np.cross(phat2,R1))
D32 = dotProduct(phat1, np.cross(phat2,R2))
D33 = dotProduct(phat1, np.cross(phat2,R3))

p1 = (c1*D11 + c2*D12 + c3*D13)/(c1*D0)
p2 = (c1*D21 + c2*D22 + c3*D23)/(c2*D0)
p3 = (c1*D31 + c2*D32 + c3*D33)/(c3*D0)

#functions that help with opperations
def scalarTimesVector(list, scalar):
    listcopy = list.copy()
    for i in range(len(list)):
        listcopy[i] = list[i] * scalar
    return listcopy

def listSubtraction(list1,list2):
    newList = []
    for i in range(len(list1)):
        newList.append(list1[i] - list2[i])
    return newList

#create three different triangles
r1_vec = listSubtraction(scalarTimesVector(phat1, p1), R1)
r2_vec = listSubtraction(scalarTimesVector(phat2, p2), R2)
r3_vec = listSubtraction(scalarTimesVector(phat3, p3), R3)

r2 = np.linalg.norm(r2_vec)

r2dot_vec = scalarTimesVector(listSubtraction(r3_vec, r1_vec), 1/Tau)


#recalculate Tau

def recalculatet(ti, p1):
    c = 173.144633 #speed of light (AU/day)
    ti_new = ti - p1/c
    return ti_new

def listAddition(l1,l2):
    listnew = []
    for i in range(len(l1)):
        listnew.append(l1[i] + l2[i])
    return listnew


r2old = r2 + 1
count = 0



# print(D11,D12,D13) This works
# print(D21,D22,D23)
# print(D31,D32,D33)
# print(" ")
# print(D0)

# print(p1,p2,p3) wrong
# print(r1_vec,r2_vec,r3_vec) wrong

#print(c1,c2,c3) wrong



#print(Tau1,Tau3, Tau)wrong
while np.abs(r2old - r2) > 10**-12 and count < 90:
    r2old = r2
    count += 1
    #[time correction] account for speed of light and movement of asteroid
    t1_loop = recalculatet(t1, p1)
    t2_loop = recalculatet(t2, p2)
    t3_loop = recalculatet(t3, p3)
    Tau1 = k * (t1_loop - t2_loop)
    Tau3 = k * (t3_loop - t2_loop)

    Tau = k * (t3_loop - t1_loop)


    # r2 = np.sqrt(r2_vec[0]**2 + r2_vec[1]**2 + r2_vec[2]**2)
    ##hold_r2 = r2

    mu = 1

    # u= mu / r2**3
    # z= dotProduct(r2_vec,r2dot_vec) / r2**2
    # q= dotProduct(r2dot_vec,r2dot_vec) / r2**2 - u

   
    f1 = f(Tau1,r2_vec,r2dot_vec,option)
    
    
    f3 = f(Tau3,r2_vec,r2dot_vec,option)
    
    g1 = g(Tau1,r2_vec,r2dot_vec,option)
    
    g3 = g(Tau3,r2_vec,r2dot_vec,option)
    

    c1 = g3/(f1*g3 - g1*f3)
    c3 = -g1/(f1*g3 - g1*f3)



    p1 = (c1*D11 + c2*D12 + c3*D13)/(c1*D0)
    p2 = (c1*D21 + c2*D22 + c3*D23)/(c2*D0)
    p3 = (c1*D31 + c2*D32 + c3*D33)/(c3*D0)

    r1_vec = listSubtraction(scalarTimesVector(phat1, p1), R1) 
    r2_vec = listSubtraction(scalarTimesVector(phat2, p2), R2)
    r3_vec = listSubtraction(scalarTimesVector(phat3, p3), R3)

    d1 = -f3 / (f1*g3 - f3*g1)
    d3 = f1 / (f1*g3 - f3*g1)

    r2dot_vec = listAddition(scalarTimesVector(r1_vec, d1), scalarTimesVector(r3_vec, d3)) #idk where to put this
    
    r2 = np.sqrt(r2_vec[0]**2 + r2_vec[1]**2 + r2_vec[2]**2)
    ##r2old = hold_r2




print("MY FINAL STUFF")
print(r2_vec)
print(r2dot_vec)

#-----------------------------------------------------
#               BABY OD STARTS HERE
#-----------------------------------------------------
#2023 July 23 6:00 UTC
TIME =pd.Timestamp(year = 2023, month = 7, day = 23, hour = 6, minute = 0, second = 0, tz = 'UTC')
TIME = TIME.to_julian_date()

print("BIG TIME", TIME)

#match my variables between files
r2_dot = r2dot_vec
r2 = r2_vec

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
print("Mm: ", Mm)








sqrtOfu = 0.017202098948 #* 149597870700 #converted to meters

n = sqrtOfu / np.sqrt(a**3)
print("n", n)
#{2}

M = np.radians(Mm) + n*(TIME-t2_loop)

print("M:", np.degrees(M) % 360)

print("FINAL OUTPUTS")
#OUTPUT
print("Position Vector: ", r2_vec)
print("Velocity Vector: ", scalarTimesVector(r2dot_vec, k))

print(" ")

print("range to the asteroid for the central observation: ", p2)
