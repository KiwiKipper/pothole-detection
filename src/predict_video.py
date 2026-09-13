"""Run a trained detector over a video and write an annotated copy.

Example:
    python src/predict_video.py --weights path/to/best.pt --source ride.mp4 --conf 0.5
"""
import argparse
from pathlib import Path

import cv2
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--weights", required=True, help="trained weights, e.g. best.pt")
    parser.add_argument("--source", required=True, help="input video")
    parser.add_argument("--conf", type=float, default=0.5, help="minimum confidence to draw a box")
    parser.add_argument("--out", default=None, help="output path (default: data/output-videos/<name>-conf<conf>.mp4)")
    args = parser.parse_args()

    source = Path(args.source)
    out_path = Path(args.out) if args.out else Path("data/output-videos") / f"{source.stem}-conf{args.conf}.mp4"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(source))
    ok, frame = cap.read()
    if not ok:
        raise SystemExit(f"Could not read {source}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    height, width = frame.shape[:2]
    writer = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))

    model = YOLO(args.weights)
    frame_idx = 0
    while ok:
        result = model(frame, conf=args.conf, verbose=False)[0]
        for x1, y1, x2, y2, score, class_id in result.boxes.data.tolist():
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 4)
            label = f"{result.names[int(class_id)]} {score:.2f}"
            cv2.putText(frame, label, (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 0), 3, cv2.LINE_AA)
        writer.write(frame)

        if frame_idx % int(fps * 10) == 0:
            print(f"{frame_idx / fps:7.1f} s  ({frame_idx} frames)")
        frame_idx += 1
        ok, frame = cap.read()

    cap.release()
    writer.release()
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
