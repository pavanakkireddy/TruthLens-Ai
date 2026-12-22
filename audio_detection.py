
import os
import sys
import torch
import numpy as np
import soundfile as sf

from pathlib import Path
from math import gcd
from scipy.signal import resample_poly
from huggingface_hub import hf_hub_download

print("\n===== TRUTHLENS AI =====")
print("AUDIO DEEPFAKE DETECTION")

MODEL_ID = "SpeechAntiSpoofingBenchmarks/AASIST"
MODEL_DIR = Path("aasist_model")
MODEL_DIR.mkdir(exist_ok=True)

model = None
device = "cpu"
model_error = None

# Load model
try:
    print("\nLoading audio detection model...")

    hf_hub_download(
        repo_id=MODEL_ID,
        filename="_net.py",
        local_dir=str(MODEL_DIR)
    )

    weight_path = hf_hub_download(
        repo_id=MODEL_ID,
        filename="AASIST.pth",
        local_dir=str(MODEL_DIR)
    )

    sys.path.insert(0, str(MODEL_DIR))

    from _net import Model

    config = {
        "architecture": "AASIST",
        "nb_samp": 64600,
        "first_conv": 128,
        "filts": [
            70, [1, 32], [32, 32],
            [32, 64], [64, 64]
        ],
        "gat_dims": [64, 32],
        "pool_ratios": [0.5, 0.7, 0.5, 0.5],
        "temperatures": [2.0, 2.0, 100.0, 100.0]
    }

    device = "cuda" if torch.cuda.is_available() else "cpu"

    model = Model(config)

    checkpoint = torch.load(
        weight_path,
        map_location="cpu",
        weights_only=True
    )

    if "state_dict" in checkpoint:
        checkpoint = checkpoint["state_dict"]

    model.load_state_dict(checkpoint, strict=True)
    model.to(device)
    model.eval()

    print("Audio model loaded successfully!")

except Exception as error:
    model_error = str(error)
    print("Audio model loading failed:", model_error)


# Audio detection function
def detect_audio(audio_path):

    print("\n===== AUDIO ANALYSIS =====")
    print("File:", audio_path)

    if not os.path.isfile(audio_path):
        return {
            "status": "error",
            "media_type": "audio",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": "Audio file not found."
        }

    if model is None:
        return {
            "status": "error",
            "media_type": "audio",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": f"Model unavailable: {model_error}"
        }

    try:
        print("Processing audio...")

        audio, sample_rate = sf.read(
            audio_path,
            dtype="float32"
        )

        if audio.ndim == 2:
            audio = np.mean(audio, axis=1)

        if len(audio) == 0:
            raise ValueError("Audio file is empty.")

        print("Original Sample Rate:", sample_rate)

        if sample_rate != 16000:
            divisor = gcd(sample_rate, 16000)

            audio = resample_poly(
                audio,
                16000 // divisor,
                sample_rate // divisor
            )

        if len(audio) >= 64600:
            audio = audio[:64600]
        else:
            audio = np.tile(
                audio,
                (64600 // len(audio)) + 1
            )[:64600]

        audio_tensor = torch.from_numpy(
            audio.astype(np.float32)
        ).unsqueeze(0).to(device)

        print("Running AASIST model...")

        with torch.no_grad():
            _, logits = model(audio_tensor)
            probabilities = torch.softmax(logits, dim=1)[0]

        spoof_score = probabilities[0].item()
        real_score = probabilities[1].item()

        prediction = (
            "Potentially spoofed"
            if spoof_score > real_score
            else "Likely bona fide"
        )

        confidence = round(
            max(spoof_score, real_score) * 100, 2
        )

        print("\n===== AUDIO DETECTION RESULTS =====")
        print("Potential Spoof Score:", round(spoof_score * 100, 2), "%")
        print("Bona Fide Score:", round(real_score * 100, 2), "%")
        print("Final Prediction:", prediction)
        print("Confidence Score:", confidence, "%")
        print("Audio analysis completed!")

        return {
            "status": "completed",
            "media_type": "audio",
            "prediction": prediction,
            "confidence": confidence,
            "findings": (
                f"Potential spoof score: {spoof_score * 100:.2f}%. "
                f"Bona fide score: {real_score * 100:.2f}%. "
                "Experimental model scores, not calibrated probabilities."
            )
        }

    except Exception as error:
        print("\nAudio detection error:", error)

        return {
            "status": "error",
            "media_type": "audio",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": str(error)
        }


# Standalone testing
if __name__ == "__main__":

    audio_path = input(
        "\nEnter audio file path: "
    ).strip().strip('"')

    result = detect_audio(audio_path)

    print("\n===== TRUTHLENS AI FINAL RESULT =====")
    print(result)
