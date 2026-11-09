import csv
import glob
import os

import cv2

folder = "ground-truth/route_subset"
rows_out = []

for img_path in sorted(glob.glob(os.path.join(folder, "*.jpg"))):
    name = os.path.splitext(os.path.basename(img_path))[0]
    print(f"Current file: {name}")

    txt_path = os.path.join(folder, name + ".txt")
    if not os.path.exists(txt_path):
        print("no label file for", name)
        continue
    
    img = cv2.imread(img_path)
    H, W = img.shape[:2]

    with open(txt_path) as f:
        rows = [line.split() for line in f if line.strip()]

    for i, (cls, xc, yc, w, h) in enumerate(rows, start=1):
        rows_out.append([os.path.basename(img_path), i, cls, xc, yc, w, h, ""])

        xc_p, yc_p = float(xc) * W, float(yc) * H
        w_p, h_p = float(w) * W, float(h) * H
        x1, y1 = int(xc_p - w_p / 2), int(yc_p - h_p / 2)
        x2, y2 = int(xc_p + w_p / 2), int(yc_p + h_p / 2)
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, str(i), (x1, max(y1 - 4, 12)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    cv2.imwrite(os.path.join("ground-truth/numbered", name + "_numbered.jpg"), img)

with open("route_labels.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["image", "hold_id", "class_id", "xc", "yc", "w", "h", "route_id"])
    writer.writerows(rows_out)