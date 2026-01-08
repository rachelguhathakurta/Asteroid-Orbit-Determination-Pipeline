
x = 490 
y = 293 

rap = 5
rin = 8
rout = 13


import numpy as np
import math 
import copy
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
import matplotlib.pyplot as plt 



#Thank you Kavish
def get_img_data(path):
    #path is the location of the fits file on your computer
    image_file = get_pkg_data_filename(path)
    image_data = np.array(fits.getdata (image_file), dtype = np.float32)
    return image_data #this returns a numpy array of the fits file

image = get_img_data('aptest.fit')
apphottest = get_img_data('Astro Pset 6 - apphottest.fit')

#(image)

centerEstimate_X = 93 - 1
centerEstimate_Y = 285 - 1

#----------------------
#annulus (donut removal)

annSum = 0
rout = 10 #radius of outer donut
rin = 5 #radius of inner donut
imageForDonut = copy.deepcopy(image)
imageForDonut = imageForDonut[centerEstimate_Y - rout: centerEstimate_Y + rout + 1, centerEstimate_X - rout: centerEstimate_X + rout +1 ]

#set everything outside and inside of donut to 0

for x in range(len(imageForDonut)):
    for y in range(len(imageForDonut[x])):
        row_new = np.abs(x-rout)
        col_new = np.abs(y-rout)   # row_new and col_new is the distance that the value is from the center
        if np.sqrt(row_new**2 + col_new**2) > rout or np.sqrt(row_new**2 + col_new**2) < rin :
            imageForDonut[x][y] = 0



#find average skybackground

imageForDonutCopy = imageForDonut
#find the sum of the columns 

sum_donut = 0
total_pixels = 0
for p in range(len(imageForDonutCopy)):
    for q in range(len(imageForDonutCopy[p])):
        sum_donut += imageForDonutCopy[p][q]
        if imageForDonutCopy[p][q] != 0:
            total_pixels += 1



averageBackground =  sum_donut / total_pixels





rap = 3


#roi is a square
roi = image[centerEstimate_Y - rap: centerEstimate_Y + rap + 1, centerEstimate_X - rap : centerEstimate_X + rap + 1]


#turn roi into a circle
circle_roi = roi

for row in range(len(roi)):
    for col in range(len(roi[row])):
        row_new = np.abs(row-rap)
        col_new = np.abs(col-rap)   # row_new and col_new is the distance that the value is from the center
        if np.sqrt(row_new**2 + col_new**2) > rap:
            roi[row][col] = 0


print(circle_roi)
# plt.imshow(circle_roi)
# plt.show()



 #FINDING X POSITION#


#Find sum along the x axis
sumsXaxis = []

sum = 0
for x in range(len(circle_roi)):
    for i in range(len(circle_roi[x])):
        sum += circle_roi[x][i]
    sumsXaxis.append(sum)
    sum = 0

#Find sum along the y axis

sumsYaxis = []

sumY = 0
for t in range(len(circle_roi[0])):
    for w in range(len(circle_roi)):
        sumY += circle_roi[t][w]
    sumsYaxis.append(sumY)
    sumY = 0


#FINDING X POSITION



numerator = 0
for j in range(len(sumsXaxis)):
    numerator += sumsXaxis[j] * (j+1)

denominator = 0
for k in range(len(sumsXaxis)):
    denominator += sumsXaxis[k] 

xPosition = numerator/denominator +  centerEstimate_X - rap 
print("x:", xPosition )

#FINDING Y POSITION

numeratorY = 0
for u in range(len(sumsYaxis)):
    numeratorY += sumsYaxis[u] * (u+1)

denominatorY = 0
for z in range(len(sumsYaxis)):
    denominatorY += sumsYaxis[z] 


yPosition = numeratorY/denominatorY +  centerEstimate_Y - rap 
print("y:", yPosition )

#Uncertainty for X
uncertaintyX = 0
for v in range(len(sumsXaxis)):
    print(v, np.sqrt((sumsXaxis[v] * (sumsXaxis[v] - 1))))
    uncertaintyX += np.sqrt(sumsXaxis[v]*(v - numerator/denominator)**2)

Nx = np.sum(sumsXaxis)

uncertaintyX = uncertaintyX / np.sqrt((Nx * (Nx - 1)))

#uncertainty for Y

uncertaintyY = 0
for v in range(len(sumsYaxis)):
    print(v, np.sqrt((sumsYaxis[v] * (sumsYaxis[v] - 1))))
    uncertaintyY += np.sqrt(sumsYaxis[v]*(v - numerator/denominator)**2)

Ny = np.sum(sumsYaxis)

uncertaintyY = uncertaintyY / np.sqrt((Ny * (Ny - 1)))



print("unceratintyX", uncertaintyX)
print("unceratintyY", uncertaintyY)

#==================================================
#                 New code starts
#==================================================




#ADU and nap of apperature
ADU_app = 0
nap = 0
for pp in range(len(circle_roi)):
    for qq in range(len(circle_roi)):
        ADU_app += circle_roi[pp][qq]
        if circle_roi[pp][qq] != 0:
            nap += 1



print("ADU", ADU_app)
print(nap)

#ADU and nap of annulus

ADU_an = sum_donut
nan = total_pixels

#calculate Signal
S = ADU_app - nap * (ADU_an / nan)
print("S:", S)
#Calculate SNR

darkCurrent = 10
readNoise = 6.48
gain = 0.75
p2 = readNoise**2 + ((gain**2)/12)
SNR_numerator = np.sqrt(S * gain)
SNR_den = np.sqrt(1 + nap*(1+(nap/nan)) * ((averageBackground * gain + darkCurrent + p2)/S/gain))

SNR = SNR_numerator / SNR_den

print(SNR)
            

#bengi
#error for S
noise = S / SNR
print("noise", noise)
#instrumental magnitude

minst = -2.5*math.log10(S)
print(minst)

#magnitude uncertainty

magUncert = 1.0857/SNR



print(magUncert)
print(" ")
print("----------------")
print(" ")
print("x = ", xPosition, " ±",  uncertaintyX, "; y = ", yPosition, " ±", uncertaintyY, "Apperature contains: ", nap )
print("S = ", S, " ± ", noise, " (SNR) = ", SNR)
print("minst = ", minst, " ± ",  magUncert)

