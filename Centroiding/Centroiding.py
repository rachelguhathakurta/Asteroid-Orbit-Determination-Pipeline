import numpy as np
import copy
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename



#Thank you Kavish
def get_img_data(path):
    #path is the location of the fits file on your computer
    image_file = get_pkg_data_filename(path)
    image_data = np.array(fits.getdata (image_file), dtype = np.float32)
    return image_data #this returns a numpy array of the fits file

image = get_img_data('aptest.fit')
print("MIDDLE", image[293][490])
#(image)

centerEstimate_X = 490
centerEstimate_Y = 293

#----------------------
#annulus (donut removal)

annSum = 0
rout = 13 #radius of outer donut
rin = 8 #radius of inner donut
imageForDonut = copy.deepcopy(image)
imageForDonut = imageForDonut[centerEstimate_X - rout: centerEstimate_X + rout + 1, centerEstimate_Y - rout : centerEstimate_Y + rout + 1]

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

print("sum donut")
print(sum_donut)
print(total_pixels)

averageBackground =  sum_donut / total_pixels


print(averageBackground)


rap = 5


#roi is a square
roi = image[centerEstimate_X - rap: centerEstimate_X + rap + 1, centerEstimate_Y - rap : centerEstimate_Y + rap + 1]


#turn roi into a circle
circle_roi = roi

for row in range(len(roi)):
    for col in range(len(roi[row])):
        row_new = np.abs(row-rap)
        col_new = np.abs(col-rap)   # row_new and col_new is the distance that the value is from the center
        if np.sqrt(row_new**2 + col_new**2) > rap:
            roi[row][col] = 0


#print(circle_roi)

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

print("SUMYAXIS", sumsYaxis)
#--------------------------------
## {{{{subtract background}}}} ##

for a in range (len(circle_roi)):
    for b in range(len(circle_roi[a])):
        if circle_roi[a][b] != 0:
            circle_roi[a][b] = circle_roi[a][b] - averageBackground




#--------------------------------
 #FINDING X POSITION#

print(" ")
print(circle_roi)
print(" ")
print(sumsXaxis)

numerator = 0
for j in range(len(sumsXaxis)):
    numerator += sumsXaxis[j] * (j+1)

denominator = 0
for k in range(len(sumsXaxis)):
    denominator += sumsXaxis[k] 


xPosition = numerator/denominator +  centerEstimate_X - rap - 1
print("x:", xPosition )

#FINDING Y POSITION

numeratorY = 0
for u in range(len(sumsYaxis)):
    numeratorY += sumsYaxis[u] * (u+1)

denominatorY = 0
for z in range(len(sumsYaxis)):
    denominatorY += sumsYaxis[z] 


yPosition = numeratorY/denominatorY +  centerEstimate_Y - rap - 1
print("y:", yPosition )

print(sumsXaxis)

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







##########HEOIHWEPROuihw[e(HT{(EWHT{(WEHT{(UWTEHPIUETG)})})})]


#recenter to the actual center not the estimated center

# center_Y = 293.1050439267245
# center_X = 490.1050439267245

# center_image = image[293 - rap: 293 + rap + 1, 490 - rap : 490 + rap + 1]  #image[center_Y - rap: center_Y + rap + 1, center_X - rap : center_X + rap + 1]

# #remove background
# for a in range (len(center_image)):
#     for b in range(len(center_image[a])):
#         if center_image[a][b] != 0:
#            center_image[a][b] = center_image[a][b] - averageBackground

# #turn into circle

# circle_center_roi = center_image

# for row in range(len(circle_center_roi)):
#     for col in range(len(circle_center_roi[row])):
#         row_new = np.abs(row-rap)
#         col_new = np.abs(col-rap)   # row_new and col_new is the distance that the value is from the center
#         if np.sqrt(row_new**2 + col_new**2) >= rap:
#             circle_center_roi[row][col] = 0

# print(circle_center_roi)


# #ADU and nap of apperature
# ADU_app = 0
# nap = 0
# for pp in range(len(circle_roi)):
#     for qq in range(len(circle_roi)):
#         ADU_app += circle_roi[pp][qq]
#         if circle_roi[pp][qq] != 0:
#             nap += 1


# print("ADU", ADU_app)
# print(nap)

# #ADU and nap of annulus

# ADU_an = sum_donut
# nan = total_pixels

# #Find S

# S = ADU_app - nap * (ADU_an / nan)

# print("S", S)








#--------------------------------
## {{{{subtract background}}}} ##

# for a in range (len(circle_roi)):
#     for b in range(len(circle_roi[a])):
#         if circle_roi[a][b] != 0:
#             circle_roi[a][b] = circle_roi[a][b] - averageBackground


#print(circle_roi)



#--------------------------------