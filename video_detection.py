
import cv2
import torch
from transformers import pipeline
from PIL import Image

print("===== TRUTHLENS AI =====")
print("VIDEO DEEPFAKE DETECTION")

# Load pretrained image detector
MODEL_NAME = "umm-maybe/AI-image-detector"

print("\nLoading AI model...")

detector = pipeline(
    "image-classification",
    model=MODEL_NAME
)

print("Model loaded successfully!")


def detect_video(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video!")
        return

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if frame_count <= 0:
        print("Error: Video contains no readable frames!")
        cap.release()
        return

    print("\nTotal Frames:", frame_count)

    scores = []
    selected_frames = 10

    # Select frames at regular intervals
    for i in range(selected_frames):

        frame_number = int(
            i * frame_count / selected_frames
        )

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

        ret, frame = cap.read()

        if not ret:
            continue

        # Convert BGR to RGB
        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        image = Image.fromarray(frame)

        results = detector(image)

        print(f"\nFrame {i + 1}:")

        for result in results:
            print(
                result["label"],
                ":",
                round(result["score"] * 100, 2),
                "%"
            )

        # Check actual model label mapping
        fake_result = next(
            (r for r in results
             if r["label"].lower() in
             ["artificial", "fake", "ai-generated"]),
            None
        )

        if fake_result:
            scores.append(fake_result["score"])

    cap.release()

    print("\n===== VIDEO ANALYSIS =====")

    if not scores:
        print("No recognized fake label found.")
        print("Check the model's label mapping.")
        return

    average_score = sum(scores) / len(scores)

    print(
        "Average selected-frame fake score:",
        round(average_score * 100, 2),
        "%"
    )

    print("Frames analysed:", len(scores))


