
import os

def analyze(file_path):

    if not os.path.isfile(file_path):
        return {
            "status": "error",
            "media_type": "unknown",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": "File not found."
        }

    extension = os.path.splitext(file_path)[1].lower()

    try:
        if extension in [".jpg", ".jpeg", ".png", ".webp"]:
            from image_detection import detect_image
            result = detect_image(file_path)
            media_type = "image"

        elif extension in [".mp4", ".avi", ".mov", ".mkv"]:
            from video_detection import detect_video
            result = detect_video(file_path)
            media_type = "video"

        elif extension in [".wav", ".mp3", ".flac", ".ogg"]:
            from audio_detection import detect_audio
            result = detect_audio(file_path)
            media_type = "audio"

        else:
            return {
                "status": "error",
                "media_type": "unknown",
                "prediction": "inconclusive",
                "confidence": None,
                "findings": "Unsupported file format."
            }

        if not isinstance(result, dict):
            raise ValueError("Detection function did not return a dictionary.")

        result["media_type"] = media_type
        result.setdefault("confidence", result.get("model_score_percent"))
        result.setdefault("status", "completed")
        result.setdefault("prediction", "inconclusive")
        result.setdefault("findings", "Analysis completed.")

        return result

    except Exception as error:
        return {
            "status": "error",
            "media_type": media_type if "media_type" in locals() else "unknown",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": str(error)
        }


if __name__ == "__main__":

    print("===== TRUTHLENS AI =====")

    file_path = input(
        "Enter image, video, or audio file path: "
    ).strip().strip('"')

    result = analyze(file_path)

    print("\n===== TRUTHLENS AI RESULT =====")
    print(result)
