import cv2
import os
from pycocotools.coco import COCO

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(BASE, "datasets/coco/images/val2017")
ANN = os.path.join(BASE, "datasets/coco/annotations/person_keypoints_val2017.json")

def visualize_coco_sample():
    coco = COCO(ANN)
    cat_ids = coco.getCatIds(catNms=["person"])
    img_id = coco.getImgIds(catIds=cat_ids)[0]

    img_info = coco.loadImgs(img_id)[0]
    img_path = os.path.join(IMG_DIR, img_info["file_name"])
    img = cv2.imread(img_path)

    ann_ids = coco.getAnnIds(imgIds=img_id, catIds=cat_ids)
    anns = coco.loadAnns(ann_ids)

    for ann in anns:
        kps = ann["keypoints"]
        for i in range(0, len(kps), 3):
            x, y, v = kps[i:i+3]
            if v > 0:
                cv2.circle(img, (int(x), int(y)), 3, (0,255,0), -1)

    cv2.imshow("COCO Keypoints", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    visualize_coco_sample()
