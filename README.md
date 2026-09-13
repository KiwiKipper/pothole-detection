# pothole-detector

Detecting potholes in GoPro footage filmed from a motorbike, as the first step toward scoring roads from footage riders upload.

**Status: v0.1, beta.** A first fine-tuned model exists and has been run over my own ride footage. It is undertrained, and it was trained on public data that doesn't look much like a camera mounted on a bike. Both are being fixed next (see [Roadmap](#roadmap)).

## What's here so far

1. Fine-tuned a **YOLO26n** detector (Ultralytics) on a public pothole dataset.
2. Recorded rides with a GoPro mounted on my motorbike.
3. Ran the model over those rides at confidence thresholds of 0.25, 0.5 and 0.75 to see how it behaves on real footage.
4. An early script for streaming a wired GoPro into OpenCV, from when the plan was a real-time warning (dropped, see [docs/decisions.md](docs/decisions.md)).

## Results (v0.1, run `train-5`)

Validation split of the public dataset, final epoch. Not my own footage.

| Metric | Value |
|---|---|
| mAP50 | 0.70 |
| mAP50-95 | 0.37 |
| Precision | 0.77 |
| Recall | 0.60 |

| Setting | Value |
|---|---|
| Base model | `yolo26n.pt` (COCO pretrained) |
| Dataset | Roboflow Universe `pothole-tla1m` v1: 2,961 train / 520 val images |
| Epochs | 20 |
| Image size / batch | 640 / 16 |
| Hardware | CPU, about 10 minutes per epoch |

![Training curves](results/train-5/results.png)

Reading the curves:

- **Undertrained, not overfitting.** Validation losses were still falling at epoch 20 and the train/val gap wasn't widening. mAP50 had only just started to flatten, and mAP50-95 was still climbing.
- **mAP50-95 is about half of mAP50.** The model finds potholes, but its boxes are loose. Some of that is potholes having fuzzy edges, and some is inconsistent box tightness in the public labels, which more training can't fix.

More plots (PR curve, F1 curve, confusion matrix, sample validation predictions) are in [results/train-5](results/train-5).

## What I found on my own footage

The public dataset is mostly close-up images. My footage is a wide, forward-facing camera at bike height, moving at speed, on New Zealand chipseal, with motion blur and changing light. The validation numbers above don't transfer to that, and I'm not quoting them as if they do.

The next useful number is how the model scores on frames from my own rides that I've labelled myself. Labelling is in progress.

## Limitations

- Trained on third-party public data with a clear gap to the real input.
- 20 epochs on CPU. A longer run is needed before the numbers mean much.
- Loose boxes (low mAP50-95).
- Not a safety device and not a road condition survey. It's a model's opinion.
- GoPro GPS is accurate to a few metres, so the planned road scoring works per road section, never per individual pothole.

## Roadmap

**v0.2: a better model**
- [ ] Train for up to 150 epochs with early stopping, on a GPU
- [ ] Merge the larger RDD road damage dataset with the Roboflow set, and add clean-road images as background negatives
- [ ] Add my own labelled GoPro frames to training, holding some rides back as an own-footage test set
- [ ] Report public-split and own-footage metrics side by side
- [ ] A short annotated clip of the model running on a ride, at the top of this README

**v0.3: from video to road scores**
- [ ] Extract the GPS track from the GoPro telemetry (GPMF) stream
- [ ] Run the model on frames sampled a few times a second, tagged with time and position
- [ ] Snap detections to OpenStreetMap road segments
- [ ] Score each segment by how consistently potholes are detected across passes, with a minimum number of passes before a segment gets a score

**v1.0: the app**
- [ ] Django backend: accounts, video uploads, and a processing queue (inference is too slow to run inside a web request)
- [ ] Flutter app: sign in, upload a ride, and a map of the worst sections of road
- [ ] Privacy: trim the start and end of every uploaded GPS track and publish only aggregated road scores

## Repository layout

```
configs/     dataset YAML files (paths relative to the repo root)
data/        not tracked, see data/README.md
docs/        decisions.md: the reasoning behind the main choices
models/      not tracked, see models/README.md
results/     metrics and plots from each training run
src/         training, video inference, GoPro streaming
```

## Running it

Python 3.11 to 3.13.

```
python -m venv .venv
source .venv/Scripts/activate      # Windows Git Bash; .venv/bin/activate elsewhere
pip install -r requirements.txt
```

Get the dataset (see [data/README.md](data/README.md)), then from the repo root:

```
python src/train.py --data configs/dataset-v1.yaml --epochs 150 --device 0
python src/predict_video.py --weights path/to/best.pt --source ride.mp4 --conf 0.5
```

## Credits

- Dataset: [Pothole on Roboflow Universe](https://universe.roboflow.com/object-detection-fp0fr/pothole-tla1m/dataset/1), licensed CC BY 4.0. I didn't create or label it. I fine-tuned on it.
- Model and training framework: [Ultralytics](https://github.com/ultralytics/ultralytics), AGPL-3.0.
