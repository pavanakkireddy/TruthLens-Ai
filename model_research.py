
"""
TruthLens AI
Task 1: Research and Selection of Pretrained Models

Purpose:
Identify and document pretrained models for:
1. Image deepfake detection
2. Video deepfake detection
3. Audio deepfake detection
"""

import json
from datetime import date

# Selected pretrained AI models
models = [
    {
        "model_name": "ForensicHub",
        "media_type": "Image",
        "purpose": "Fake image detection and manipulation localization",
        "framework": "PyTorch",
        "repository": "https://github.com/scu-zjz/ForensicHub",
        "selection_reason": "Supports multiple image forensic detection methods",
        "selected": True
    },
    {
        "model_name": "DeepfakeBench",
        "media_type": "Video",
        "purpose": "Face deepfake detection",
        "framework": "PyTorch",
        "repository": "https://github.com/SCLBD/DeepfakeBench",
        "selection_reason": "Provides multiple pretrained deepfake detection methods",
        "selected": True
    },
    {
        "model_name": "AASIST",
        "media_type": "Audio",
        "purpose": "AI-generated and spoofed speech detection",
        "framework": "PyTorch",
        "repository": "https://github.com/jieqiangt/AAsist",
        "selection_reason": "Uses spectro-temporal features to detect spoofed speech",
        "selected": True
    }
]


def display_models():
    print("\n===== TRUTHLENS AI =====")
    print("PRETRAINED MODEL RESEARCH REPORT")
    print("Date:", date.today())
    print("=" * 55)

    for model in models:
        print("\nModel Name:", model["model_name"])
        print("Media Type:", model["media_type"])
        print("Purpose:", model["purpose"])
        print("Framework:", model["framework"])
        print("Repository:", model["repository"])
        print("Reason:", model["selection_reason"])
        print("Selected:", model["selected"])

    print("\nTotal Models Selected:", len(models))


def save_report():
    report = {
        "project": "TruthLens AI",
        "task": "Research and Selection of Pretrained Models",
        "date": str(date.today()),
        "models": models
    }

    with open("model_research_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\nReport saved successfully!")
    print("File: model_research_report.json")


if __name__ == "__main__":
    display_models()
    save_report()
