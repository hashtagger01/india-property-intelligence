"""
Generate SHA-256 signature files for trained model artifacts.
Run after training: python -m ml.sign_models
"""

import hashlib
from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parent / "model"


def compute_sha256(filepath: Path) -> str:
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def sign_all():
    pkl_files = list(MODEL_DIR.glob("*.pkl"))
    if not pkl_files:
        print(f"No .pkl files found in {MODEL_DIR}")
        return

    for pkl in pkl_files:
        sha = compute_sha256(pkl)
        sig_path = pkl.with_suffix(pkl.suffix + ".sha256")
        sig_path.write_text(f"{sha}  {pkl.name}\n")
        print(f"  OK {pkl.name} -> {sha[:16]}...")

    print(f"\nSigned {len(pkl_files)} model file(s).")


if __name__ == "__main__":
    print("Signing model artifacts...")
    sign_all()
