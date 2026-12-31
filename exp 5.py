import cv2
import matplotlib.pyplot as plt

def analyze_histogram(image):
    colors = ('b', 'g', 'r')

    for i, color in enumerate(colors):
        histogram = cv2.calcHist(
            [image], [i], None, [256], [0, 256]
        )

        plt.plot(histogram, color=color)
        plt.xlim([0, 256])

    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity Levels")
    plt.ylabel("Number of Pixels")
    plt.show()


img = cv2.imread("image.jpg.jpeg")

if img is None:
    print("Image not found")
else:
    cv2.imshow("Original Image", img)
    analyze_histogram(img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
