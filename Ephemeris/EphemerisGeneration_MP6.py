#Rachel Guhathakurta
#Math/Physics PS 6: Ephemeris Generation
#7/9/2023

print("hello ") 
import numpy as np

e = 0.09619878680571502
a = 1.844166011011208 
I = 23.66310678852568 
Ω = 132.1025646044957 
ω = 129.0712937388337 
M0 = 315.8154532795419 

t0 =2457600.5

t = 2457753.5
#{1}

sqrtOfu = 0.017202098948 * 149597870700 #converted to meters
n = sqrtOfu / np.sqrt(a**3)

#{2}

M = M0 + n(t-t0)

#{3}

def solvekep(M):                  #I changed each of the trig function to having an np in
    Eguess = M                    #in the front so it could access the numpy library
    Mguess = Eguess - e*np.sin(Eguess)
    Mtrue = M
    while abs(Mguess - Mtrue) > 1e-004:  # "<" switched to ">" because we want to keep finding a closer and
        Mguess = Eguess - e*np.sin(Eguess)# and closer M value, which would require the loop to continue
        Eguess = Eguess - (Eguess - e*np.sin(Eguess) - Mtrue) / (1 - e*np.cos(Eguess))
    return Eguess


E = solvekep(M0)

#{4}

x = a * (np.cos(E) - e)
y = a*np.sqrt(1-e**2) * np.sin(E)
z = 0

r = np.sqrt(x**2 + y**2)
f = np.arccos(x/r)

#{5}

X = r(np.cos(f+ω)*np.cos(I)*np.sin(f+ω))
Y = r(np.cos(I)*np.cos(Ω)*np.sin(f+ω) + np.cos(f+ω))
Z = r*np.sin(I)*np.sin(f+ω)

R = [X,Y,Z]

#{6} #earth to sun
Xe2s= 0.1622574792271105 
Ye2s =-0.8898465251735662
Ze2s =-0.3857858846641696

r = [Xe2s, Ye2s, Ze2s]
#{7}

pVec = R + r

#{8}
ε = 0.40903920322 #radians

pxeq = pVec[0]
pyeq = pVec[1]*np.cos(ε) - pVec[2]*np.sin(ε)
pzeq = pVec[1]*np.sin(ε) + pVec[z]*np.cos(ε)

#{9}

p = np.sqrt(pxeq**2 + pyeq**2 + pzeq**2)


δ = pzeq / p
a = np.arccos(pxeq / p*np.cos(δ))

print(δ)
print(a)

