import cv2
import numpy as np
image1 = cv2.imread("rocky.jpg")
image2 = cv2.imread("galaxy.jpg")

#weighted addition
weighted_sum = cv2.addWeighted(image1, 0.4, image2, 0.6, 0)
cv2.imshow("weighted", weighted_sum)
cv2.waitKey(0)

#subtraction
sub = cv2.subtract(image1, image2)
cv2.imshow("subtracted", sub)
cv2.waitKey(0)

#resize
p = cv2.imread("pikachu.png")
resize = cv2.resize(p, (200, 200))
cv2.imshow("resized", resize)
cv2.waitKey(0)

#erosion of an image corners are trimmed in erosion
kernel = np.ones((67,67), np.uint8)
a = cv2.erode(p, kernel)
cv2.imshow("eroded", a)
cv2.waitKey(0)

#gaussian blur - used mostly in machine learning processing steps
g = cv2.GaussianBlur(p,(67,67), 0)
cv2.imshow("gausian blurred", g)
cv2.waitKey(0)

#median blur - used in digital processing preserves edges but removes noise
m = cv2.medianBlur(p, 67)
cv2.imshow("median blurred", m)
cv2.waitKey(0)

#bilateral blur - only sharp edges are preserved here
l = cv2.bilateralFilter(p, 67, 73, sigmaSpace= 75)

#67 - diameter of the pixel neighberhood
#73 - sigma colour - how much intensity differences influence filtering
#75 - sigma space -  how far pixels in space can influence each other
#larger values = more distant pixels will affect the blur

cv2.imshow("bilateral blur", l)
cv2.waitKey(0)

o = cv2.imread("rotated.jpg")
n = cv2.copyMakeBorder(o, 15, 15, 15, 15, cv2.BORDER_CONSTANT, value = (180, 35, 247))
cv2.imshow("bordered", n)
cv2.waitKey(0)

i = cv2.copyMakeBorder(o, 15, 15, 15, 15, cv2.BORDER_REFLECT, value = (180, 35, 247))
cv2.imshow("bordered", i)
cv2.waitKey(0)

cv2.destroyAllWindows()
