# Project Summary
This project aims to help colorblind climbers identify routes by detecting holds in climbing wall photos and grouping them by estimated color. Hover over a hold in the interactive viewer to outline the holds in its predicted group.

Notebook 01 uses the local single-class `climbing_holds_final/` dataset to fine-tune and evaluate YOLOv8n. The project's dataset reference is [ClimbingHoldDetection on Roboflow](https://universe.roboflow.com/patrick-4jkja/climbingholddetection-5pem8).

[Link to our Final Project Report video](https://docs.google.com/videos/d/16kJ8tN1E3qTBRmpXQyKyg7mkeujPvUwc97MfResnjsM/play?usp=sharing)

# Setup and Run Instructions
Install dependencies with `uv sync`

Run `01_train_detector.ipynb` to validate a checkpoint and evaluate it on the test split by default. Set `RUN_TRAINING = True` to fine-tune YOLOv8n or `RUN_TEST = False` to skip test evaluation. This notebook is NOT required to run the following notebooks.

Run `02_detect_holds.ipynb` to load a checkpoint, detect holds, and export boxes, image hashes, settings, and overlays to `artifacts/detections/<RUN_NAME>/`. Notebook 03 can reuse an existing detection export if the run name is the same.

Run `03_compare_route_grouping.ipynb` to compare RGB, CIELAB, and circular HSV K-means on the same saved detections. It exports cluster assignments, overlays, and an interactive viewer, which can be used by opening `artifacts/grouping/<RUN_NAME>/route_viewer.html` in a browser. The viewer uses CIELAB by default. The notebook also evaluates grouping directly on the annotated boxes in `ground-truth/route_labels.csv` for images in `ground-truth/route_subset/`.

### Configuring Runs
The above notebooks have many parameters and variables that can be tuned. These can be adjusted inside `run_config.py`.

By default, notebook 02 runs detection on the images in `ground-truth/route_subset`, and the run is called `test_ground_truth`.

For a new run, edit `IMAGE_DIR` and `RUN_NAME` in `run_config.py`, then run notebooks 02 and 03 in order. Both reload the file when you run their setup cells. Notebook 02 writes to `artifacts/detections/<RUN_NAME>/`. Notebook 03 reads from that folder and writes to `artifacts/grouping/<RUN_NAME>/`.

Notebook 02 will raise an error if its detection export folder already exists. Notebook 03 can rerun against the same detection export and overwrite files in its grouping output directory.

The `DEFAULT_CHECKPOINT` in `run_config.py` is `runs/climbing_holds/yolov8n_training/weights/best.pt`, but you can also set a custom one using `CHECKPOINT_PATH`.

# Results

## Detector evaluation

Both splits used the `best.pt` checkpoint. [Detection metrics CSV](results/metrics/detection_metrics.csv)

| Split | mAP@0.50 | mAP@0.50–0.95 | Precision | Recall |
| --- | ---: | ---: | ---: | ---: |
| Validation | 0.7196 | 0.3464 | 0.775 | 0.651 |
| Test | 0.7644 | 0.3738 | 0.741 | 0.717 |

## Route grouping

Detected-hold ARI scores grouped detections matched one-to-one to labeled boxes at IoU ≥ 0.50. Annotated-hold ARI uses the labeled boxes directly, skipping the detection notebook 02. Oracle ARI uses the best tested K per image based on the true labels. [Grouping metrics CSV](results/metrics/grouping_metrics.csv)

| Evaluation | Color representation | Images | Mean holds | Mean selected K | Mean ARI | Mean oracle ARI |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Detected holds | Circular HSV | 14 | 31.36 | 3.43 | 0.4591 | — |
| Detected holds | CIELAB | 14 | 31.36 | 4.36 | 0.6116 | — |
| Detected holds | RGB | 14 | 31.36 | 4.50 | 0.3872 | — |
| Annotated holds | Circular HSV | 14 | 27.07 | 3.29 | 0.4480 | 0.7433 |
| Annotated holds | CIELAB | 14 | 27.07 | 4.50 | 0.6327 | 0.7461 |
| Annotated holds | RGB | 14 | 27.07 | 4.36 | 0.4094 | 0.5234 |

Detection matching metrics are averaged per image and shared across methods.

| Mean precision | Mean recall | Mean missed holds | Mean extra detections |
| ---: | ---: | ---: | ---: |
| 0.8699 | 0.9925 | 0.21 | 4.50 |

## Figures

![Grouping ARI comparison](results/figures/grouping_ari_comparison.png)

![hold grouping across color representations](results/figures/grouping_comparison.png)

![Example of ARI across tested K-values](results/figures/ari_vs_k_example.png)

## Failure Case Examples

![Failure case 1](results/failure-examples/incorrect-grouping.png)

In this CIELAB overlay for `ground-truth/route_subset/`, group G2 includes green, black, and brown holds.

![Failure case 2](results/failure-examples/incorrect-grouping2.png)

In the above screenshot of the route viewer, a gray hold is grouped with purple holds.

![Failure case 3](results/failure-examples/tags_detected.png)
The above image is from running notebook 02 on `personal-pics/`. The directory contains images we collected on our own and are not from the ClimbingHoldDetection dataset. Since the images in ClimbingHoldDetection did not include route tags but our images did, the model incorrectly identified those tags as holds. 

# AI Usage
AI was used throughout the project to assist in planning, coding, evaluation, and iteration. It helped us identify the appropriate stages of our project and how to divide it into data preprocessing, fine-tuning, detection, and grouping. Afterwards it was used to create the three notebooks. Based on evaluation results, AI was also helpful in giving pointers on how to adjust parameters to get closer to our validation criteria. 
