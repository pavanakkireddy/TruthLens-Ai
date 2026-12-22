
import cv2
from PIL import Image
import image_detection


def detect_video(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        return {
            "status": "error",
            "media_type": "video",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": "Unable to open video."
        }

    try:
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        if frame_count <= 0:
            return {
                "status": "error",
                "media_type": "video",
                "prediction": "inconclusive",
                "confidence": None,
                "findings": "Video contains no readable frames."
            }

        if not image_detection.load_model():
            return {
                "status": "error",
                "media_type": "video",
                "prediction": "inconclusive",
                "confidence": None,
                "findings": "Image detection model could not be loaded."
            }

        scores = []
        frames_to_check = min(10, frame_count)

        for i in range(frames_to_check):
            frame_number = int(i * frame_count / frames_to_check)

            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
            success, frame = cap.read()

            if not success:
                continue

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = Image.fromarray(frame)

            results = image_detection.detector(image)

            artificial_score = next(
                (
                    float(item["score"])
                    for item in results
                    if item["label"].lower() == "artificial"
                ),
                None
            )

            if artificial_score is not None:
                scores.append(artificial_score)

        if not scores:
            return {
                "status": "inconclusive",
                "media_type": "video",
                "prediction": "inconclusive",
                "confidence": None,
                "findings": "No recognized artificial label was returned."
            }

        average_score = sum(scores) / len(scores)
        confidence = round(average_score * 100, 2)

        if confidence >= 70:
            prediction = "potentially_manipulated"
        elif confidence > 30:
            prediction = "inconclusive"
        else:
            prediction = "likely_authentic"

        return {
            "status": "completed",
            "media_type": "video",
            "prediction": prediction,
            "confidence": confidence,
            "findings": (
                f"Average artificial score across "
                f"{len(scores)} analysed frames: {confidence}%."
            ),
            "frames_analysed": len(scores),
            "model": image_detection.MODEL_NAME
        }

    except Exception as error:
        return {
            "status": "error",
            "media_type": "video",
            "prediction": "inconclusive",
            "confidence": None,
            "findings": str(error)
        }

    finally:
        cap.release()


