"""Run settings shared by notebooks 01, 02, and 03."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Change these for a new detection and grouping run.
RUN_NAME = 'test_ground_truth'
IMAGE_DIR = ROOT / 'ground-truth/route_subset' # for testing with ground truth
# IMAGE_DIR = ROOT / 'personal-pics' # for testing with images we took, includes failure set

# Existing checkpoint for notebook 01; also overrides its saved selection in notebook 02.
# None uses DEFAULT_CHECKPOINT in notebook 01 and the saved selection/default in 02.
CHECKPOINT_PATH = None
DEFAULT_CHECKPOINT = ROOT / 'runs/climbing_holds/yolov8n_training/weights/best.pt'

ARTIFACTS = ROOT / 'artifacts'
DETECTION_DIR = ARTIFACTS / 'detections' / RUN_NAME
GROUPING_DIR = ARTIFACTS / 'grouping' / RUN_NAME

# Shared training/validation/inference image size and detection settings
CONFIDENCE = 0.15
IMAGE_SIZE = 640
IOU = 0.5

# Grouping settings
K_MAX = 20
ELBOW_MIN_STRENGTH = 0.05
# Shared single-color check in conventional CIELAB (Euclidean / Delta E 76).
# Starting values: tune on validation examples, not held-out ARI.
SINGLE_COLOR_ENABLED = True
SINGLE_COLOR_LAB_THRESHOLD = 20.0
SINGLE_COLOR_PERCENTILE = 90.0
RANDOM_STATE = 42
N_INIT = 10
USE_SATURATION_MASK = True
SATURATION_THRESHOLD = 60
MIN_MASK_PIXELS = 5
METHODS = ['rgb', 'lab', 'circular_hsv']

# Fixed annotations used to evaluate grouping.
LABELS_PATH = ROOT / 'route_labels.csv'
ANNOTATED_IMAGE_DIR = ROOT / 'ground-truth/route_subset'
