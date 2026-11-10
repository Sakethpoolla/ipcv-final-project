Run `uv sync`

Run the notebooks from the repository root using the project Python environment:

1. `01_train_detector.ipynb`: fine-tune YOLO, validate a selected checkpoint, and optionally evaluate the test split. Training is disabled by default; the existing `yolov8n_training-3/weights/best.pt` checkpoint is selected. Saves `artifacts/detector_selection.json` for the next notebook.
2. `02_detect_holds.ipynb`: load that checkpoint (or the existing checkpoint fallback), detect holds, and export boxes, image hashes, settings, and overlays under `artifacts/detections/test_conf025/`. Select a new run name for another export; existing exports are protected from overwriting.
3. `03_compare_route_grouping.ipynb`: compare RGB and CIELAB K-means using the same saved detections and pixel selection. Circular HSV is included alongside RGB and CIELAB. Saves assignments and evaluates grouping independently on annotated boxes from `route_labels.csv` and `ground-truth/route_subset/`. Prediction hold IDs are not annotation IDs, so annotated-box ARI is a grouping-only metric.

Choose the checkpoint, detection threshold, elbow search settings, and preprocessing using validation examples before final test evaluation. Notebook 03 selects K per image and color representation with an automated elbow rule: maximum gap below the normalized inertia curve's endpoint chord, searching K=1 through 8 with the current settings and capped by the available data. Weak, flat, or insufficient curves fall back to K=1 and are flagged for review. It saves curves and selected K values under `artifacts/grouping/test_conf025_elbow_rgb_lab_hsv/`, preserving the earlier fixed-K results. RGB, CIELAB, and circular HSV use the same elbow rule but can select different K values. Use a new grouping output directory to preserve each experiment.

`rock_climbing_detection.ipynb` remains the original exploratory notebook and is unchanged by this separation.

