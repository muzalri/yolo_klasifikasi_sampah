"""
Lightweight FastAPI inference server for NGROK (HTTP only, no SSL needed)

Ngrok will handle HTTPS automatically, so we only need HTTP server here.

How to use:
1. Run this server: python scripts/infer_server_ngrok.py
2. In another terminal, run: ngrok http 8000
3. Copy the HTTPS URL from ngrok (e.g., https://abc123.ngrok.io)
4. Open that URL on your mobile device
5. Camera will work because ngrok provides valid HTTPS!
"""
from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import io
from PIL import Image
import numpy as np
from pathlib import Path
import os
import traceback

try:
    from ultralytics import YOLO
except Exception:
    YOLO = None

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

WEB_DIR = Path(__file__).resolve().parents[1] / 'web'
if WEB_DIR.exists():
    app.mount('/static', StaticFiles(directory=str(WEB_DIR)), name='static')

MODEL = None


@app.on_event('startup')
def load_model():
    global MODEL
    if YOLO is None:
        print('ultralytics not available. Install requirements to run model inference.')
        return

    # Look for a trained model first
    candidates = [
        Path('runs') / 'classify' / 'train6' / 'weights' / 'best.pt',
        Path('runs') / 'classify' / 'train' / 'weights' / 'best.pt',
        Path('runs') / 'train' / 'weights' / 'best.pt',
        Path('best.pt'),
        Path('weights') / 'best.pt',
    ]
    model_path = None
    for c in candidates:
        if c.exists():
            model_path = str(c)
            break

    if model_path is None:
        print('No trained weights found, falling back to yolov8n-cls.pt (internet required).')
        model_path = 'yolov8n-cls.pt'

    try:
        MODEL = YOLO(model_path)
        print(f'✅ Loaded model: {model_path}')
    except Exception as e:
        print('Failed to load model:', e)
        traceback.print_exc()


@app.get('/', response_class=HTMLResponse)
def index():
    index_file = WEB_DIR / 'index.html'
    if index_file.exists():
        return FileResponse(str(index_file))
    return HTMLResponse('<h3>Open the mobile UI at / (web/index.html) after creating the web folder.</h3>')


def pil_to_np(img: Image.Image) -> np.ndarray:
    return np.array(img)


@app.post('/predict')
async def predict(image: UploadFile = File(...)):
    """Accepts an image file (multipart/form-data) and returns JSON prediction.

    Returns:
      - For classification models: {type: 'classification', label:, confidence:}
      - For detection models: {type: 'detection', predictions: [{label, confidence, bbox:[x1,y1,x2,y2]}...]}
    """
    if MODEL is None:
        return JSONResponse({'error': 'Model not loaded. Check server logs.'}, status_code=503)

    try:
        contents = await image.read()
        pil = Image.open(io.BytesIO(contents)).convert('RGB')
        arr = pil_to_np(pil)

        # Run prediction
        results = MODEL.predict(source=arr, imgsz=640, conf=0.25)
        # results is a list-like; take first
        r = results[0]

        # If detection: r.boxes has boxes
        preds = []
        if hasattr(r, 'boxes') and r.boxes is not None and len(r.boxes) > 0:
            for box in r.boxes:
                # box.xyxy, box.conf, box.cls
                xyxy = box.xyxy.cpu().numpy().tolist()[0]
                conf = float(box.conf.cpu().numpy()[0])
                cls = int(box.cls.cpu().numpy()[0])
                label = MODEL.names.get(cls, str(cls)) if hasattr(MODEL, 'names') else str(cls)
                preds.append({'label': label, 'confidence': conf, 'bbox': xyxy})
            return JSONResponse({'type': 'detection', 'predictions': preds})

        # Else try classification
        if hasattr(r, 'probs') and r.probs is not None:
            # Use Ultralytics Probs object properties (top1, top1conf)
            idx = int(r.probs.top1)  # Index of highest probability class
            conf = float(r.probs.top1conf)  # Confidence of top1 class
            label = MODEL.names.get(idx, str(idx)) if hasattr(MODEL, 'names') else str(idx)
            return JSONResponse({'type': 'classification', 'label': label, 'confidence': conf})

        # fallback: try to read class from r.boxes.cls if single result
        if hasattr(r, 'boxes') and r.boxes is not None and len(r.boxes) == 0 and hasattr(r, 'names'):
            return JSONResponse({'type': 'empty', 'message': 'No boxes and no probs available.'})

        return JSONResponse({'type': 'unknown', 'message': 'Could not parse model result.'}, status_code=500)

    except Exception as e:
        traceback.print_exc()
        return JSONResponse({'error': str(e)}, status_code=500)


if __name__ == '__main__':
    print('='*70)
    print('🚀 Starting HTTP Server for NGROK')
    print('='*70)
    print('📝 Langkah-langkah:')
    print('   1. Server ini akan berjalan di http://localhost:8000')
    print('   2. Buka terminal baru, jalankan: ngrok http 8000')
    print('   3. Copy URL HTTPS dari ngrok (contoh: https://abc123.ngrok.io)')
    print('   4. Buka URL tersebut di HP untuk akses kamera!')
    print('='*70)
    print()
    
    uvicorn.run(
        app, 
        host='0.0.0.0', 
        port=8000, 
        reload=False
    )
