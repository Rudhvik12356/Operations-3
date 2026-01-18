import cv2

image = cv2.imread("openCV\ironMan.jpg", cv2.IMREAD_COLOR)

cv2.imshow("Captain America", image)
cv2.waitKey(0)
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

cv2.imshow("Captain America", gray_image)
cv2.waitKey(0)

row, col = image.shape[:2]
m = cv2.getRotationMatrix2D((col/2, row/2), 45, 1)
result = cv2.warpAffine(image, m, (col, row))
cv2.imwrite("rotated", result)
#grayscale using conversions
print(image.shape)
row, col = image.shape[:2]
for i in range(row):
    for j in range(col):
        image[i, j] = sum(image[i, j])*0.33
        print(image[i, j])
cv2.imshow("Manual Grayscale", image)
cv2.waitKey(0)        