
import cv2
import time

cap = cv2.VideoCapture("video.mp4")

if not cap.isOpened():
    print("Video not found")
else:
    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 30

    print("Original FPS:", fps)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Original Video", frame)
        time.sleep(1 / fps)

        # Slow motion
        cv2.imshow("Slow Motion", frame)
        time.sleep(1 / (fps / 2))

        # Fast motion
        cv2.imshow("Fast Motion", frame)
        time.sleep(1 / (fps * 2))

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
