import cv2
import numpy as np

image = cv2.imread("openCV/thor.jpg", 1)
kernel = np.ones((2, 2), np.uint8)
image1 = cv2.erode(image, kernel)
cv2.imshow("Eroded Image", image1)
cv2.waitKey(0)
cv2.imwrite("openCV/thorEroded.jpg", image1)

gaussian = cv2.GaussianBlur(image, (7, 7), 0.7)
cv2.imwrite("openCV/thorBlurred.jpg", gaussian)
cv2.imshow("Blurred Image", gaussian)
cv2.waitKey(0)

median = cv2.medianBlur(image, 5)
cv2.imwrite("openCV/thorBlurred2.jpg", median)
cv2.imshow("Blurred 2 Image", median)
cv2.waitKey(0)

bilateral = cv2.bilateralFilter(image, 7, 0,0)
cv2.imwrite("openCV/thorBlurred3.jpg", bilateral)
cv2.imshow("Blurred 3 Image", bilateral)
cv2.waitKey(0)

border = cv2.copyMakeBorder(image, 20, 10, 5, 15, cv2.BORDER_CONSTANT, value=1)
cv2.imwrite("openCV/thorBorder.jpg", border)
cv2.imshow("Border Image", border)
cv2.waitKey(0)

border2 = cv2.copyMakeBorder(image, 20, 10, 5, 15, cv2.BORDER_REFLECT, value =1)
cv2.imwrite("openCV/thorBorder.jpg", border)
cv2.imshow("Border 1 Image", border)
cv2.waitKey(0)