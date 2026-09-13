"""Fine-tune a YOLO detector on a pothole dataset.

Run from the repository root, for example:
    python src/train.py --data configs/dataset-v1.yaml --epochs 150 --device 0

Set --epochs high and let --patience stop the run once validation fitness stops
improving. Ultralytics keeps best.pt automatically.
"""
import argparse

from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", default="configs/dataset-v1.yaml", help="dataset YAML")
    parser.add_argument("--model", default="yolo26n.pt", help="starting weights")
    parser.add_argument("--epochs", type=int, default=150)
    parser.add_argument("--patience", type=int, default=25, help="epochs without improvement before stopping")
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=16, help="lower this if you run out of memory")
    parser.add_argument("--device", default="cpu", help="'cpu', a GPU index like 0, or '0,1'")
    parser.add_argument("--workers", type=int, default=8, help="dataloader threads")
    parser.add_argument("--name", default=None, help="run name under runs/detect/")
    args = parser.parse_args()

    model = YOLO(args.model)
    model.train(
        data=args.data,
        epochs=args.epochs,
        patience=args.patience,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        workers=args.workers,
        name=args.name,
    )
    model.val()


if __name__ == "__main__":
    main()
