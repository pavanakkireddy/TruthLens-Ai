
from transformers import pipeline
from PIL import Image

# TruthLens AI - Image Detection

MODEL_NAME = "umm-maybe/AI-image-detector"

detector = None
model_error = None


def load_model():
    global detector, model_error

    if detector is not None:
        return True

    try:
        detector = pipeline(
            "image-classification",
            model=MODEL_NAME
        )
        return True

    except Exception as error:
        model_error = str(error)
        return False


def detect_image(image_path):
    if not load_model():
        return {
            "status": "error",
            "media_type": "image",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": f"Model loading failed: {model_error}"
        }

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
                "confidence": None,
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
            "confidence": score,
            "findings": (
                f"Artificial score: {score}%, "
                f"Human score: {round(human_score * 100, 2)}%"
            ),
            "raw_scores": scores,
            "model": MODEL_NAME
        }

    except Exception as error:
        return {
            "status": "error",
            "media_type": "image",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": str(error)
        }

