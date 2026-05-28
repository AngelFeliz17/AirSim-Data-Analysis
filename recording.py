import cv2
import os
from glob import glob

# folder_path = r"C:\Users\Angel\OneDrive\Documents\AirSim\2026-05-25-22-13-30\images"

airsim_base_path = r"C:\Users\Angel\OneDrive\Documents\AirSim"

latest_folder = max(
    glob(os.path.join(airsim_base_path, "*")),
    key=os.path.getmtime
)

folder_path = os.path.join(latest_folder, "images")

images = sorted(glob(os.path.join(folder_path, "*.png")))

for image_path in images:
    img = cv2.imread(image_path)

    if img is None:
        continue

    cv2.imshow("AirSim Recording Playback", img)

    key = cv2.waitKey(150)

    if key == ord("q"):
        break
    
cv2.destroyAllWindows()