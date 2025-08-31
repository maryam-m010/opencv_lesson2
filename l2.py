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

cv2.destroyAllWindows()