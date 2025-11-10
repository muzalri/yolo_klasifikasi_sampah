import torch

print("=" * 50)
print("CEK GPU / CUDA")
print("=" * 50)
print(f"CUDA tersedia: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"Jumlah GPU: {torch.cuda.device_count()}")
    print(f"Nama GPU: {torch.cuda.get_device_name(0)}")
    print(f"CUDA Version: {torch.version.cuda}")
    print(f"Memory GPU: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
else:
    print("GPU tidak terdeteksi. Training akan menggunakan CPU (lebih lambat).")
print("=" * 50)
