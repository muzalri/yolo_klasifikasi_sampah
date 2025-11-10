Using Kaggle programmatically
-----------------------------

If you prefer to download the dataset programmatically from Kaggle, `scripts/prepare_data.py` now accepts the `--kaggle-dataset` argument and will attempt to call `kagglehub.dataset_download(<id>)` for you. Example:

```powershell
python scripts\prepare_data.py --kaggle-dataset techsash/waste-classification-data --out data --mode classification
```

Notes:
- `kagglehub` is optional; if you don't have it installed, provide a local `--src` path instead: `--src D:\datasets\waste_kaggle`.
- If `kagglehub` places the dataset in a zip file, extract it and pass the extracted folder as `--src` if needed.

# YOLO / Waste Classification (Organic vs Inorganic)

This project scaffold helps you prepare the Waste Classification Data (Kaggle) and train a model to decide whether a piece of trash is organic or inorganic.

Two supported workflows:
- Classification: recommended if your dataset contains one folder per class (e.g., `organic/`, `inorganic/`). The model predicts the label for the whole image.
- Detection: requires bounding boxes. If you don't have boxes, a quick-but-not-ideal approach generates a full-image bbox for each image (tells the model "this whole image is that class"). For real object detection you should annotate objects with bounding boxes.

What I added:
- `requirements.txt` — packages to install (Ultralytics YOLOv8 based).
- `scripts/prepare_data.py` — converts a Kaggle-style folder of class subfolders into train/val splits and creates Ultralytics data YAML for classification; optional pseudo-detection conversion.
- `train.py` — small CLI wrapper that uses `ultralytics.YOLO` to train classification or detection models.
- `data/classification.yaml` and `data/detection.yaml` — example templates.

Quick start (Windows PowerShell):

1) Create a virtual env and install deps
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2) Download Kaggle dataset and unzip to a folder, for example `D:\datasets\waste_kaggle`.

3) Prepare data for classification (assumes subfolders per class):
```powershell
python scripts\prepare_data.py --src D:\datasets\waste_kaggle --out data --mode classification --val-split 0.2
```

This writes `data/classification.yaml` pointing to `data/images/train` and `data/images/val`.

4) Train with YOLOv8 (example):
```powershell
python train.py --mode classification --data data\classification.yaml --epochs 20 --weights yolov8n.pt
```

If you want detection and you have bounding boxes in COCO or VOC, skip the pseudo-bbox step and prepare COCO/YAML accordingly. If you don't have boxes but still want to try a detector, you can generate pseudo-bboxes with the `--mode detection --pseudo-bbox` flag in the prep script — this will create a bbox covering the full image (not recommended for real detection tasks).

Notes / assumptions
- I assume the Kaggle dataset you mentioned is a folder of labeled images (one folder per label). If the dataset is different (CSV labels, or already bounding-box annotations), the prepare script will need slight adaptation — tell me the exact structure and I can adapt.
- Training detector without real bounding boxes will produce poor localization.

Next steps I can help with:
- Add a small notebook/visualizer to inspect dataset splits and example images.
- Integrate annotation instructions or a label tool recommendation (LabelImg, Roboflow, CVAT).
- Automate evaluation and export to ONNX/TensorRT.

Inference server and mobile preview
----------------------------------

I added a simple FastAPI inference server and a mobile web UI so you can use a phone camera as the front-end and send frames to the trained model.

- Server: `scripts/infer_server.py` — serves `web/index.html` and exposes `POST /predict` which accepts an image and returns JSON (classification label+confidence or detection predictions with bounding boxes).
- Frontend: `web/index.html` — a tiny page that uses getUserMedia to capture the device camera, sends frames to `/predict`, and overlays results.

How to run the server (PowerShell):
```powershell
# create and activate venv (if not yet)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Run the server
python scripts\infer_server.py
```

Open your mobile browser and go to `http://<YOUR_PC_IP>:8000/` (replace `<YOUR_PC_IP>` with your computer's LAN IP, e.g., `192.168.1.12`).

Notes and tips
- Firewall: ensure your PC allows inbound traffic on port 8000 on the LAN (or run the phone browser on the same machine via `localhost`).
- Model selection: the server tries to load `runs/train/weights/best.pt` or `best.pt`. If none found it will try `yolov8n.pt` (this requires internet to download the pretrained weights). Replace the path in `scripts/infer_server.py` if you have a different location.
- Performance: inference on CPU will be slower; use a GPU-enabled environment for better FPS.

If you want, I can:
- Add a WebSocket version to reduce latency.
- Add an option to run inference in the browser (TF.js/ONNX.js) so mobile does not need to upload frames.
- Integrate authentication or secure access for production.


