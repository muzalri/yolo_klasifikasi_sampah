"""
Prepare Kaggle-style waste dataset for training with Ultralytics YOLOv8.

This script accepts either a local `--src` folder (expected to contain one subfolder per class),
or it can download a Kaggle dataset using `--kaggle-dataset` which calls
`kagglehub.dataset_download(<id>)` and uses the returned path.

Usage examples:
    # classification (expects folders: organic/, inorganic/)
    python scripts\prepare_data.py --src D:\datasets\waste_kaggle --out data --mode classification --val-split 0.2

    # download from Kaggle using kagglehub (example id: techsash/waste-classification-data)
    python scripts\prepare_data.py --kaggle-dataset techsash/waste-classification-data --out data --mode classification

    # detection with pseudo-bboxes (creates a full-image bbox per image) - not ideal
    python scripts\prepare_data.py --src D:\datasets\waste_kaggle --out data --mode detection --pseudo-bbox --val-split 0.2

This script does not attempt to parse existing COCO/VOC annotations. If you have those, tell me the exact format
and I will add support.
"""
import argparse
import os
import shutil
import random
from pathlib import Path
import yaml
from tqdm import tqdm

# kagglehub is optional; we'll import it dynamically if the user requests a download
KAGGLEHUB_AVAILABLE = False
try:
    import kagglehub
    KAGGLEHUB_AVAILABLE = True
except Exception:
    KAGGLEHUB_AVAILABLE = False

random.seed(42)


def prepare_classification(src, out, val_split=0.2):
    src = Path(src)
    out = Path(out)
    # expected structure: src/<class>/*.jpg
    classes = [p.name for p in src.iterdir() if p.is_dir()]
    if not classes:
        raise SystemExit(f"No class subfolders found in {src}. Expected folders like 'organic', 'inorganic'.")

    images_out = out / 'images'
    train_out = images_out / 'train'
    val_out = images_out / 'val'
    for p in [train_out, val_out]:
        p.mkdir(parents=True, exist_ok=True)

    # copy images into train/val preserving class subfolders
    for cls in classes:
        print(f'\nMemproses kelas: {cls}')
        files = list((src / cls).glob('*'))
        print(f'  Total file: {len(files)}')
        random.shuffle(files)
        cut = int(len(files) * (1 - val_split))
        train_files = files[:cut]
        val_files = files[cut:]
        print(f'  Train: {len(train_files)}, Val: {len(val_files)}')

        cls_train_dir = train_out / cls
        cls_val_dir = val_out / cls
        cls_train_dir.mkdir(parents=True, exist_ok=True)
        cls_val_dir.mkdir(parents=True, exist_ok=True)

        print(f'  Copying {len(train_files)} files ke train...')
        for f in tqdm(train_files, desc=f'  Train {cls}'):
            shutil.copy(f, cls_train_dir / f.name)
        print(f'  Copying {len(val_files)} files ke val...')
        for f in tqdm(val_files, desc=f'  Val {cls}'):
            shutil.copy(f, cls_val_dir / f.name)

    # write simple YAML for ultralytics classification
    data_yaml = {
        'path': str(out / 'images'),
        'train': 'train',
        'val': 'val',
        'nc': len(classes),
        'names': classes,
    }
    with open(out / 'classification.yaml', 'w', encoding='utf8') as f:
        yaml.safe_dump(data_yaml, f, sort_keys=False)
    print(f"Prepared classification dataset in {out}. classes={classes}")


def prepare_detection_pseudo(src, out, val_split=0.2):
    """Create YOLO TXT labels with a single bbox covering the whole image for each image.
    This is only useful for quick experiments; it doesn't teach the model to localize smaller objects."""
    src = Path(src)
    out = Path(out)
    images_out = out / 'images'
    labels_out = out / 'labels'
    train_img = images_out / 'train'
    val_img = images_out / 'val'
    train_lbl = labels_out / 'train'
    val_lbl = labels_out / 'val'
    for p in [train_img, val_img, train_lbl, val_lbl]:
        p.mkdir(parents=True, exist_ok=True)

    classes = [p.name for p in src.iterdir() if p.is_dir()]
    if not classes:
        raise SystemExit(f"No class subfolders found in {src}. Expected folders like 'organic', 'inorganic'.")

    for cls_idx, cls in enumerate(classes):
        print(f'\nMemproses kelas: {cls} (index={cls_idx})')
        files = list((src / cls).glob('*'))
        print(f'  Total file: {len(files)}')
        random.shuffle(files)
        cut = int(len(files) * (1 - val_split))
        train_files = files[:cut]
        val_files = files[cut:]
        print(f'  Train: {len(train_files)}, Val: {len(val_files)}')

        print(f'  Copying {len(train_files)} files ke train + generate pseudo bbox...')
        for f in tqdm(train_files, desc=f'  Train {cls}'):
            shutil.copy(f, train_img / f.name)
            # full-image bbox in normalized xywh: center 0.5,0.5, width=1.0, height=1.0
            with open(train_lbl / (f.stem + '.txt'), 'w', encoding='utf8') as t:
                t.write(f"{cls_idx} 0.5 0.5 1.0 1.0\n")

        print(f'  Copying {len(val_files)} files ke val + generate pseudo bbox...')
        for f in tqdm(val_files, desc=f'  Val {cls}'):
            shutil.copy(f, val_img / f.name)
            with open(val_lbl / (f.stem + '.txt'), 'w', encoding='utf8') as t:
                t.write(f"{cls_idx} 0.5 0.5 1.0 1.0\n")

    # write detection YAML
    data_yaml = {
        'path': str(out / 'images'),
        'train': 'train',
        'val': 'val',
        'nc': len(classes),
        'names': classes,
    }
    with open(out / 'detection.yaml', 'w', encoding='utf8') as f:
        yaml.safe_dump(data_yaml, f, sort_keys=False)
    print(f"Prepared pseudo-detection dataset in {out}. classes={classes}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--src', required=False, help='Source dataset folder (folders per class)')
    parser.add_argument('--kaggle-dataset', required=False, help='Optional: Kaggle dataset id to download (e.g. techsash/waste-classification-data) using kagglehub')
    parser.add_argument('--out', required=True, help='Output folder (data)')
    parser.add_argument('--mode', choices=['classification', 'detection'], default='classification')
    parser.add_argument('--val-split', type=float, default=0.2)
    parser.add_argument('--pseudo-bbox', action='store_true', help='When mode=detection, create full-image pseudo bboxes')
    args = parser.parse_args()

    # If user requested a Kaggle download, attempt to download and set args.src
    if args.kaggle_dataset:
        if not KAGGLEHUB_AVAILABLE:
            raise SystemExit('kagglehub is not installed. Install it or provide --src pointing to a local folder.')
        print(f'Downloading Kaggle dataset: {args.kaggle_dataset} ...')
        path = kagglehub.dataset_download(args.kaggle_dataset)
        print('Downloaded dataset to:', path)
        # kagglehub may return a path to archive or folder — try to use it directly
        args.src = path

    if not args.src:
        raise SystemExit('Either --src or --kaggle-dataset must be provided.')

    if args.mode == 'classification':
        prepare_classification(args.src, args.out, args.val_split)
    else:
        if args.pseudo_bbox:
            prepare_detection_pseudo(args.src, args.out, args.val_split)
        else:
            print('Detection mode without pseudo-bbox requires existing bbox annotations (COCO/VOC).')


if __name__ == '__main__':
    main()

