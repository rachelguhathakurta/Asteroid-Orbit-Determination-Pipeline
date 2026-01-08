import numpy as np

file = open("LSPRtestinput2.txt", 'r')
elements = file.read().split('\n')
smallerElements = []
for s in elements:
    smallerElements.append(s.split(' '))

#print(smallerElements)

x = []
y = []
asc = []
dec = []

xFloat = []
yFloat = []


print("shape", len(elements))

for fileLength in range(len(elements) - 1):
    x.append(smallerElements[fileLength][0])

for fileLength in range(len(elements) - 1):
    y.append(smallerElements[fileLength][1])

for fileLength in range(len(elements) - 1):
    asc.append(smallerElements[fileLength][2])

for fileLength in range(len(elements) - 1):
    dec.append(smallerElements[fileLength][3])

def colonBeGone(listName):
    for j in range (len(listName)):
        number = listName[j].replace(':', '')
        listName[j] = number
colonBeGone(asc)
colonBeGone(dec)

print(dec)
#we convert into all degrees and also change items to floats

for k in range(len(dec)):
    hourToDeg = float(dec[k][0:3])
    minToDeg = float(dec[k][3:5]) /60
    secToDeg = float(dec[k][5:10]) /3600
    allDegrees = (hourToDeg + minToDeg + secToDeg)
    dec[k]= allDegrees


for i in range(len(asc)):
    degrees = float(asc[i][0:2]) * 15
    minToDeg = float(asc[i][2:4]) /60 * 15
    secToDeg = float(asc[i][4:9]) /3600 * 15
    allDegrees = degrees + minToDeg + secToDeg
    asc[i]= allDegrees

# change x and y items into floats too

for k in x:
    xFloat.append(float(k))

for r in y:
    yFloat.append(float(r))

#creating the A matrix

N = 12
xSum = sum(xFloat) #populate xSum
ySum = sum(yFloat) #populate ySum
x2Sum = 0
y2Sum = 0
xySum = 0

for p in xFloat:
    x2Sum += (p**2) #populate x2Sum

for s in yFloat:
    y2Sum += (s**2) #populate y2Sum

for t in range(len(xFloat)):
    xySum += xFloat[t] * yFloat[t] #populate xySum



A = np.array([[N , xSum, ySum],
              [xSum, x2Sum, xySum],
              [ySum, xySum, y2Sum ]])



Ainv = np.linalg.inv(A)

#find the right side vector in equation

##for ascension##

ascSum = sum(asc) 
ascxSum = 0
ascySum = 0

#populate the Sums

for q in range(len(asc)):
    ascxSum += asc[q] * xFloat[q]
    ascySum += asc[q] * yFloat[q] 

#make array with these values to create the left side matrix

ascArray = np.array([])
ascArray = np.append(ascArray, np.array([ascSum]))
ascArray = np.append(ascArray, np.array([ascxSum]))
ascArray = np.append(ascArray, np.array([ascySum]))


##for declination##

decSum = sum(dec) 
decxSum = 0
decySum = 0



#populate the Sums

for e in range(len(dec)):
    decxSum += dec[e] * xFloat[e] 
    decySum += dec[e] * yFloat[e] 

#make array with these values to create the left side matrix

decArray = np.array([])
decArray = np.append(decArray, np.array([decSum]))
decArray = np.append(decArray, np.array([decxSum]))
decArray = np.append(decArray, np.array([decySum]))

vector1 =  np.matmul(Ainv, ascArray) #contains b1, a11, a12
vector2 =  np.matmul(Ainv, decArray) #contains b2, a21, a22

print("****************")
print("plate constants")
print("****************")

b1 = vector1[0]
b2 = vector2[0]
a11 = vector1[1]
a12 = vector1[2]
a21 = vector2[1]
a22 = vector2[2]


print("b1: ",vector1[0], "deg")
print("b2: ",vector2[0], "deg")
print("a11: ",vector1[1], "deg/pix")
print("a12: ",vector1[2], "deg/pix")
print("a21: ",vector2[1], "deg/pix")
print("a22: ",vector2[2], "deg/pix")

print("#######################")
print("      Uncertainty ")
print("#######################")  

#RA
numeratorA = 0
numeratorD = 0
denominator = 12 - 3

for h in range(len(asc)):
   numeratorA += (asc[h] - b1 - a11 * xFloat[h] - a12 * yFloat[h])**2

RAuncertainty = np.sqrt(numeratorA / denominator) * 3600
RAuncertaintySEC = RAuncertainty*0.07

print("RA: " + str(round(RAuncertainty,2)) + " arcsec = " + str(round(RAuncertaintySEC,3)) + " sec")

for b in range(len(dec)):
   numeratorD += (dec[b] - b2 - a21 * xFloat[b] - a22 * yFloat[b])**2

DECuncertainty = np.sqrt(numeratorD / denominator) * 3600


print("DEC: " + str(round(DECuncertainty,2)) + " arcsec")





xAstr = float(input("X position for asteroid: "))
yAstr = float(input("Y position for asteroid: "))
print("#######################")
print("      astrometry for (x,y) =  ")
print("#######################") 

ascAstr = b1 + a11 * xAstr + a12 * yAstr
decAstr = b2 + a21 * xAstr + a22 * yAstr

#convert

#(Clarice helped me here :p)

ascAstr_hours= int(ascAstr) / int(15)
ascAstr_minutes = int(((ascAstr/15) % 1 * 60 )//1)
ascAstr_seconds = (((ascAstr/15)%1) *60 % 1 ) * 60 

asc_round_hours = round(ascAstr_hours, 0)
asc_round_minutes = round(ascAstr_minutes, 0)
asc_round_seconds = round(ascAstr_seconds,2)

print("RA = " + str(asc_round_hours) + ":" + str(asc_round_minutes) + ":" + str(asc_round_seconds) )

decAstr_degrees = int (decAstr // 1)
decAstr_minutes = int((((decAstr % 1)) * 60)//1)
decAstr_seconds = ((decAstr % 1) * 60 ) % 1 *60

round_minutes = round(decAstr_minutes, 0)
round_seconds = round(decAstr_seconds,2)

print("Dec = +" + str(decAstr_degrees) + ":" + str(round_minutes) + ":0" + str(round_seconds) )

print(dec)