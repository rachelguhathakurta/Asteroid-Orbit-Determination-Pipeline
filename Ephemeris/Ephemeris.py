#Rachel Guhathakurta
#Math/Physics PS 6: Ephemeris Generation
#7/9/2023

print("hello ") 
import numpy as np
import math

e = 0.09619878680571502
a = 1.844166011011208 #AU
I = np.radians(23.66310678852568)  
Ω = np.radians(132.1025646044957)
ω = np.radians(129.0712937388337)
M0 = np.radians(315.8154532795419)

t0 =2457600.5

t = 2457753.5
#{1}

sqrtOfu = 0.017202098948 #* 149597870700 #converted to meters
print("u", sqrtOfu)
n = sqrtOfu / np.sqrt(a**3)
print("n", n)
#{2}

M = M0 + n*(t-t0)
print("M", M)
#{3}

def solvekep(M):                  #I changed each of the trig function to having an np in
    Eguess = M                    #in the front so it could access the numpy library
    Mguess = Eguess - e*np.sin(Eguess)
    Mtrue = M
    while abs(Mguess - Mtrue) > 1e-004:  # "<" switched to ">" because we want to keep finding a closer and
        Mguess = Eguess - e*np.sin(Eguess)# and closer M value, which would require the loop to continue
        Eguess = Eguess - (Eguess - e*np.sin(Eguess) - Mtrue) / (1 - e*np.cos(Eguess))
    return Eguess


E = solvekep(M)
print("E", E)

#{4}

x = a * (np.cos(E) - e)
y = a*np.sqrt(1-e**2) * np.sin(E)
z = 0

print("Small xyz", x,y)
r = np.sqrt(x**2 + y**2)

#help from clarice 
fcos = x/r
fsin = y/r
f = math.atan2(fsin,fcos) #accounts for negative output

#{5}

X = r*(np.cos(f+ω)*np.cos(Ω) - np.cos(I)*np.sin(f+ω)*np.sin(Ω))
Y = r*(np.cos(I)*np.cos(Ω)*np.sin(f+ω) + np.cos(f+ω)*np.sin(Ω))
Z = r*np.sin(I)*np.sin(f+ω)
print("XYZ", X,Y,Z)

#{6} #earth to sun
Xe2s= 0.1622658379301783
Ye2s =-0.8898476314343559
Ze2s =-0.3857804247941690

#{7}

pVec0 = X + Xe2s
pVec1 = Y + Ye2s
pVec2 = Z + Ze2s
print("PVec0", pVec0, pVec1, pVec2)

#{8}
ε = 0.4090753646985175 #radians
pxeq = pVec0
pyeq = pVec1*np.cos(ε) - pVec2*np.sin(ε)
pzeq = pVec1*np.sin(ε) + pVec2*np.cos(ε)
print("pxeq", pxeq, pyeq, pzeq)
#{9}

p = np.sqrt(pxeq**2 + pyeq**2 + pzeq**2)


#was in radians converted to degrees
δ = math.degrees(np.arcsin(pzeq / p))

Acos = pxeq / p*np.cos(δ) 
Asin = pyeq / p*np.cos(δ) 

A = math.degrees(math.atan2(Asin, Acos))
print("DEC",δ)
print("RA", A)

if A < 0 :
    A += 360
ascAstr_hours= int(int(A) / 15)
ascAstr_minutes = int(((A/15) % 1 * 60 )//1)
ascAstr_seconds = (((A/15)%1) *60 % 1 ) * 60 

asc_round_hours = round(ascAstr_hours, 0)
asc_round_minutes = round(ascAstr_minutes, 0)
asc_round_seconds = round(ascAstr_seconds,2)

print("RA = " + str(asc_round_hours) + ":" + str(asc_round_minutes) + ":" + str(asc_round_seconds) )

decAstr_degrees = int (δ // 1)
decAstr_minutes = int((((δ % 1)) * 60)//1)
decAstr_seconds = ((δ % 1) * 60 ) % 1 *60

round_minutes = round(decAstr_minutes, 0)
round_seconds = round(decAstr_seconds,2)

print("Dec =" + str(decAstr_degrees) + ":" + str(round_minutes) + ":0" + str(round_seconds) )