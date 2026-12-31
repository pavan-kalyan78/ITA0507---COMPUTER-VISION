import cv2

# Read image
img = cv2.imread("image.jpg.jpeg")

# Check image
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display grayscale image
    cv2.imshow("Grayscale Image", gray)

    # Save grayscale image
    cv2.imwrite("gray_image.jpg", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
