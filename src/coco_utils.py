import json
import os
from pycocotools.coco import COCO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COCO_ANN = os.path.join(
    BASE_DIR,
    "datasets/coco/annotations/person_keypoints_val2017.json"
)

def load_coco():
    return COCO(COCO_ANN)

def get_person_images(coco, limit=10):
    cat_ids = coco.getCatIds(catNms=["person"])
    img_ids = coco.getImgIds(catIds=cat_ids)
    return img_ids[:limit]
