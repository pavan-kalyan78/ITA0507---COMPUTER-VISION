
import cv2
import numpy as np

img = cv2.imread("image.jpg.jpeg")

if img is None:
    print("Image not found")
else:
    cv2.imshow("Original Image", img)

    kernel = np.ones((5, 5), np.uint8)

    erosion = cv2.erode(img, kernel, iterations=1)

    cv2.imshow("Eroded Image", erosion)

    cv2.imwrite("eroded_image.jpg", erosion)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
