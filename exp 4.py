import cv2

# Read the image
img = cv2.imread("image.jpg.jpeg")

# Check whether image is loaded
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply histogram equalization
    equalized = cv2.equalizeHist(gray)

    # Display equalized image
    cv2.imshow("Histogram Equalized Image", equalized)

    # Save equalized image
    cv2.imwrite("equalized_image.jpg", equalized)

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
