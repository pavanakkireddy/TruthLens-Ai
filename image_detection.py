
import torch
from transformers import pipeline
from PIL import Image

# TruthLens AI - Image Detection

print("===== TRUTHLENS AI =====")
print("Image Authenticity Detection")

# Load pretrained model
MODEL_NAME = "umm-maybe/AI-image-detector"

print("\nLoading pretrained model...")

detector = pipeline(
    "image-classification",
    model=MODEL_NAME
)

print("Model loaded successfully!")




def detect_image(image_path):
    try:
        image = Image.open(image_path).convert("RGB")
        results = detector(image)

        scores = {
            item["label"].lower(): float(item["score"])
            for item in results
        }

        artificial_score = scores.get("artificial")
        human_score = scores.get("human")

        if artificial_score is None or human_score is None:
            return {
                "status": "inconclusive",
                "media_type": "image",
                "prediction": "inconclusive",
                "score": None,
                "findings": "Expected model labels were not returned.",
                "raw_scores": scores
            }

        score = round(artificial_score * 100, 2)

        if score >= 70:
            prediction = "potentially_manipulated"
        elif score > 30:
            prediction = "inconclusive"
        else:
            prediction = "likely_authentic"

        return {
            "status": "completed",
            "media_type": "image",
            "prediction": prediction,
            "model_score_percent": score,
            "findings": (
                f"Artificial score: {score}%, "
                f"Human score: {round(human_score * 100, 2)}%"
            ),
            "raw_scores": scores,
            "model": "umm-maybe/AI-image-detector"
        }

    except Exception as e:
        return {
            "status": "error",
            "media_type": "image",
            "prediction": "inconclusive",
            "score": None,
            "findings": str(e)
        }


# Enter image path
image_path = input("\nEnter image path: ")

try:
    detect_image(image_path)

except Exception as error:
    print("Error:", error)

if __name__ == "__main__":
    path = input("Enter image path: ").strip().strip('"')

    result = detect_image(path)

    print("\n===== IMAGE DETECTION RESULT =====")
    print(result)
