"""Run settings shared by notebooks 01, 02, and 03."""

from pathlib import Path

# Shared paths
ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / 'artifacts'


# 01 — Train and evaluate the detector
RUN_TRAINING = False  # Set True to fine-tune a new model.
EPOCHS = 50
BATCH_SIZE = 8
RUN_TEST = True  # Enable after model selection is complete.

# Checkpoint and image size also apply to notebook 02.
# None uses DEFAULT_CHECKPOINT in notebook 01 and the saved selection or default in 02.
CHECKPOINT_PATH = None
DEFAULT_CHECKPOINT = ROOT / 'runs/climbing_holds/yolov8n_training/weights/best.pt'
IMAGE_SIZE = 640


# 02 — Detect holds
# Change RUN_NAME and IMAGE_DIR for a new detection and grouping run.
RUN_NAME = 'test_ground_truth'
IMAGE_DIR = ROOT / 'ground-truth/route_subset'  # For testing with our annotated ground truth images.
# IMAGE_DIR = ROOT / 'personal-pics'  # Includes the failure set.
CONFIDENCE = 0.15
IOU = 0.5
DETECTION_DIR = ARTIFACTS / 'detections' / RUN_NAME  # Notebook 03 reads this export.


# 03 — Compare route grouping
GROUPING_DIR = ARTIFACTS / 'grouping' / RUN_NAME

# Clustering and elbow selection
METHODS = ['rgb', 'lab', 'circular_hsv']
K_MAX = 20
ELBOW_MIN_STRENGTH = 0.05
RANDOM_STATE = 42
N_INIT = 10

# Shared single-color check in conventional CIELAB (Euclidean / Delta E 76).
# Starting values: tune on validation examples, not held-out ARI.
SINGLE_COLOR_ENABLED = True
SINGLE_COLOR_LAB_THRESHOLD = 20.0
SINGLE_COLOR_PERCENTILE = 90.0

# Color preprocessing
USE_SATURATION_MASK = True
SATURATION_THRESHOLD = 60
MIN_MASK_PIXELS = 5

# Fixed annotations used to evaluate grouping.
LABELS_PATH = ROOT / 'ground-truth/route_labels.csv'
ANNOTATED_IMAGE_DIR = ROOT / 'ground-truth/route_subset'
