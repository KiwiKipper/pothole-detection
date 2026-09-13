# Data

Nothing in this folder is tracked by git apart from this file. Datasets and ride footage are too large, and the datasets belong to other people.

Expected layout, which is what the files in `configs/` point to:

```
data/
├── datasets/
│   ├── Pothole.v1i.yolov11/   Roboflow set: train/ valid/ test/, each with images/ and labels/
│   └── RDD_SPLIT/             RDD road damage set split into train/ val/ test/
├── raw-riding-footage/        original GoPro .MP4 files (with GPS telemetry)
└── output-videos/             annotated videos from src/predict_video.py
```

## Datasets

**Pothole (Roboflow Universe), used for v0.1.**
[universe.roboflow.com/object-detection-fp0fr/pothole-tla1m/dataset/1](https://universe.roboflow.com/object-detection-fp0fr/pothole-tla1m/dataset/1).
Export in YOLO format and unzip into `data/datasets/Pothole.v1i.yolov11/`. One class, `Pothole`. 2,961 train, 520 validation and 13 test images. Licence CC BY 4.0.

**RDD road damage, for v0.2.**
Split into train, val and test with images and YOLO labels, then placed in `data/datasets/RDD_SPLIT/`. Check the licence of the release you download and record it here before publishing results trained on it.

## Own footage

Rides recorded on a GoPro with GPS turned on. They're not published, because GPS tracks show where people ride from and to. Labelled frames from these rides will be listed here, with how they were chosen and labelled, once that set is finished.
