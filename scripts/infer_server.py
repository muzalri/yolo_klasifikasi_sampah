"""
Lightweight FastAPI inference server that serves a small web UI and a /predict endpoint.

How it works:
- Open the page http://<host>:8000/ from a mobile browser.
- The page captures the device camera (getUserMedia) and sends frames to POST /predict as images.
- The server loads an Ultralytics YOLO model (looks for 'best.pt' in workspace or falls back to 'yolov8n.pt') and returns JSON results.

Notes:
- For true object detection you must train a detection model (with bounding boxes). If you trained classification only, the server will return classification label + confidence.
- This server is intentionally simple to be easy to run on a local machine; open port 8000 on your host and connect with mobile to http://<your-PC-IP>:8000/.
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
        print('No trained weights found, falling back to yolov8n.pt (internet required).')
        model_path = 'yolov8n.pt'

    try:
        MODEL = YOLO(model_path)
        print(f'Loaded model: {model_path}')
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
    import ssl
    
    # Generate self-signed certificate if not exists
    cert_file = Path('cert.pem')
    key_file = Path('key.pem')
    
    if not cert_file.exists() or not key_file.exists():
        print('🔒 Generating self-signed certificate for HTTPS...')
        import subprocess
        try:
            # Generate self-signed certificate using OpenSSL
            subprocess.run([
                'openssl', 'req', '-x509', '-newkey', 'rsa:4096',
                '-keyout', 'key.pem', '-out', 'cert.pem',
                '-days', '365', '-nodes',
                '-subj', '/CN=localhost'
            ], check=True, capture_output=True)
            print('✅ Certificate generated: cert.pem & key.pem')
        except (subprocess.CalledProcessError, FileNotFoundError):
            print('⚠️ OpenSSL not found. Trying Python cryptography...')
            try:
                from cryptography import x509
                from cryptography.x509.oid import NameOID
                from cryptography.hazmat.primitives import hashes
                from cryptography.hazmat.backends import default_backend
                from cryptography.hazmat.primitives.asymmetric import rsa
                from cryptography.hazmat.primitives import serialization
                import datetime
                
                # Generate private key
                key = rsa.generate_private_key(
                    public_exponent=65537,
                    key_size=2048,
                    backend=default_backend()
                )
                
                # Generate certificate
                subject = issuer = x509.Name([
                    x509.NameAttribute(NameOID.COUNTRY_NAME, u"ID"),
                    x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"Indonesia"),
                    x509.NameAttribute(NameOID.LOCALITY_NAME, u"Local"),
                    x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"Waste Detector"),
                    x509.NameAttribute(NameOID.COMMON_NAME, u"localhost"),
                ])
                
                cert = x509.CertificateBuilder().subject_name(
                    subject
                ).issuer_name(
                    issuer
                ).public_key(
                    key.public_key()
                ).serial_number(
                    x509.random_serial_number()
                ).not_valid_before(
                    datetime.datetime.utcnow()
                ).not_valid_after(
                    datetime.datetime.utcnow() + datetime.timedelta(days=365)
                ).add_extension(
                    x509.SubjectAlternativeName([
                        x509.DNSName(u"localhost"),
                        x509.DNSName(u"127.0.0.1"),
                    ]),
                    critical=False,
                ).sign(key, hashes.SHA256(), default_backend())
                
                # Write private key
                with open('key.pem', 'wb') as f:
                    f.write(key.private_bytes(
                        encoding=serialization.Encoding.PEM,
                        format=serialization.PrivateFormat.TraditionalOpenSSL,
                        encryption_algorithm=serialization.NoEncryption()
                    ))
                
                # Write certificate
                with open('cert.pem', 'wb') as f:
                    f.write(cert.public_bytes(serialization.Encoding.PEM))
                
                print('✅ Certificate generated using cryptography library')
            except ImportError:
                print('❌ Error: Install cryptography: pip install cryptography')
                print('   Or install OpenSSL and add to PATH')
                exit(1)
    
    # Run with HTTPS
    print('🚀 Starting HTTPS server...')
    print(f'📱 Access from mobile: https://192.168.18.8:8000')
    print('⚠️  You will see "Not Secure" warning - click Advanced > Proceed')
    
    uvicorn.run(
        app, 
        host='0.0.0.0', 
        port=8000, 
        reload=False,
        ssl_keyfile='key.pem',
        ssl_certfile='cert.pem'
    )
