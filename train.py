"""
Simple training wrapper using Ultralytics YOLOv8.
Supports classification and detection modes.

Example:
  # Classification (data harus path ke folder, bukan YAML)
  python train.py --mode classification --data data/images --epochs 20 --weights yolov8n.pt
  
  # Detection (data bisa YAML)
  python train.py --mode detection --data data/detection.yaml --epochs 20 --weights yolov8n.pt
"""
import argparse
from pathlib import Path
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['classification', 'detection'], default='classification')
    parser.add_argument('--data', required=True, help='Path to data (folder for classification, YAML for detection)')
    parser.add_argument('--epochs', type=int, default=20)
    parser.add_argument('--batch', type=int, default=8, help='Batch size (default 8, reduce to 4 or 2 if GPU out of memory)')
    parser.add_argument('--weights', default='yolov8n-cls.pt', help='Pretrained weights (use yolov8n-cls.pt for classification, yolov8n.pt for detection)')
    parser.add_argument('--imgsz', type=int, default=640)
    args = parser.parse_args()

    if args.mode == 'classification':
        # Ultralytics classification: data harus path ke folder (bukan YAML)
        # Folder harus berisi train/ dan val/ subdirectories
        data_path = Path(args.data)
        
        # Jika user kasih YAML, auto-extract path folder dari YAML
        if data_path.suffix in ['.yaml', '.yml']:
            print(f"WARNING: Classification mode memerlukan path folder, bukan YAML.")
            print(f"Auto-convert: menggunakan 'data/images' sebagai folder dataset.")
            data_path = Path('data/images')
        
        model = YOLO(args.weights)
        print("=" * 70)
        print(f"🚀 MULAI TRAINING CLASSIFICATION")
        print("=" * 70)
        print(f"📂 Dataset: {data_path}")
        print(f"🔢 Epochs: {args.epochs}")
        print(f"📦 Batch size: {args.batch}")
        print(f"🖼️  Image size: {args.imgsz}")
        print(f"⚙️  Weights: {args.weights}")
        print("=" * 70)
        
        # Train dengan verbose=True untuk progress detail
        results = model.train(
            data=str(data_path), 
            epochs=args.epochs, 
            batch=args.batch, 
            imgsz=args.imgsz, 
            task='classify',
            verbose=True,
            patience=50,  # early stopping patience
            save=True,
            plots=True,
            workers=4,  # kurangi workers untuk stabilitas (default 8)
        )
        
        print("\n" + "=" * 70)
        print(f"✅ TRAINING SELESAI!")
        print("=" * 70)
        print(f"📊 Model tersimpan di: runs/classify/train/weights/best.pt")
        print(f"📈 Grafik & metrics: runs/classify/train/")
        print("=" * 70)
        
    else:
        model = YOLO(args.weights)
        print("=" * 70)
        print(f"🚀 MULAI TRAINING DETECTION")
        print("=" * 70)
        print(f"📂 Dataset: {args.data}")
        print(f"🔢 Epochs: {args.epochs}")
        print(f"📦 Batch size: {args.batch}")
        print(f"🖼️  Image size: {args.imgsz}")
        print(f"⚙️  Weights: {args.weights}")
        print("=" * 70)
        
        results = model.train(
            data=args.data, 
            epochs=args.epochs, 
            batch=args.batch, 
            imgsz=args.imgsz,
            verbose=True,
            patience=50,
            save=True,
            plots=True,
        )
        
        print("\n" + "=" * 70)
        print(f"✅ TRAINING SELESAI!")
        print("=" * 70)
        print(f"📊 Model tersimpan di: runs/detect/train/weights/best.pt")
        print(f"📈 Grafik & metrics: runs/detect/train/")
        print("=" * 70)


if __name__ == '__main__':
    main()

