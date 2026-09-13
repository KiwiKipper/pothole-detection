# Decisions

The main choices on this project so far, and why.

## 1. Stopping at 20 epochs was a mistake, and the curves show it

The first real run (`train-5`) ran 20 epochs on a CPU at roughly ten minutes an epoch. At epoch 20 it reached 0.70 mAP50, 0.77 precision and 0.60 recall on the validation split.

I checked whether it was overfitting before deciding what to change. It wasn't. All three validation losses were still going down, the gap between training and validation loss wasn't growing, and mAP50-95 was still rising almost in a straight line. That's an undertrained model.

The fix is to set a high epoch limit and let early stopping (`patience`) end the run when validation fitness stops improving, rather than picking a small number to save time. The `train-5` result stays in the repo as the baseline to compare against.

The spikes in validation box loss in the first couple of epochs are warm-up noise, not a problem with the data.

## 2. Which datasets to use

While looking for more data I found plenty of "pothole" datasets that are image classification sets: folders of `pothole/` and `normal/` images with no bounding boxes. They can't train a detector, because the box positions were never recorded, and you can't convert them without relabelling everything.

The quick check is the file tree, not the description:

| File tree | Usable? |
|---|---|
| `data.yaml` plus `labels/*.txt` | Yes, YOLO format |
| One XML file per image (Pascal VOC) | Yes, after converting |
| One large JSON (COCO) | Yes, after converting |
| Only folders named by class | No, classification only |

Two things come out of this:

- **RDD** (road damage detection) is a proper detection dataset and much larger than the Roboflow set, so it's the merge candidate for v0.2.
- The clean-road images from the classification sets are still useful as **background negatives**: images with no objects in them, which help precision. That goes in as its own experiment so its effect can be measured.

## 3. No real-time in-helmet warning

The original idea was a camera on the bike warning the rider through their helmet intercom. I dropped it because the timing doesn't work.

- At 50 to 100 km/h a bike covers about 14 to 28 metres a second.
- Inference time, plus Bluetooth audio delay, plus a rider's reaction time (a second or more), means a warning needs to come about 20 to 40 metres ahead.
- A pothole only becomes reliably detectable in a wide GoPro frame at around 15 to 25 metres.

Those two ranges barely overlap, so the warning would usually come too late to be useful.

Processing recorded footage afterwards removes the time limit. It allows a bigger, slower model. It also means detections from several rides over the same road can be combined. A spot flagged on four out of five passes is probably real, and a spot flagged once in twenty passes is probably a shadow. Combining passes does work that a single frame can't, which is why a model that's only moderately good per frame is enough for scoring roads.

GoPro GPS is only accurate to a few metres, and a pothole is about half a metre across. So the scoring works on road sections, not individual potholes.

## 4. One repository

The model, the video-to-road-score pipeline and the app live in this one repository.

- The pipeline and app use the model directly. Splitting them would mean downloading releases across repositories for no benefit.
- The story that makes the project interesting is in how the pieces connect: a model trained on public data, tested on real footage, then used differently because of what that showed. Split across repositories, that disappears.
- The fine-tuned model on its own is small. As part of a working system it's worth a lot more.
