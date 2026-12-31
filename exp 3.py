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

    # Apply Canny edge detection
    edges = cv2.Canny(gray, 100, 200)

    # Display outline image
    cv2.imshow("Canny Edge Detection", edges)

    # Save the outline image
    cv2.imwrite("outline_image.jpg", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
