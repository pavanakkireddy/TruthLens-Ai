
import os

from router import identify_media
from detector import analyze_media as check_integrity
from detection import analyze as run_detection


def analyze_media(file_path, file_bytes=None):

    if not os.path.isfile(file_path):
        return {
            "status": "error",
            "ai_status": "File not found",
            "verdict": "inconclusive",
            "authenticity_score": None,
            "file_hash": None,
            "explanation": ["File not found."]
        }

    media_type = identify_media(file_path)

    if media_type == "unsupported":
        return {
            "status": "error",
            "ai_status": "Not started",
            "verdict": "inconclusive",
            "authenticity_score": None,
            "file_hash": None,
            "explanation": ["Unsupported file format."]
        }

    try:
        if file_bytes is None:
            with open(file_path, "rb") as file:
                file_bytes = file.read()

        # Step 1: File integrity check
        integrity_result = check_integrity(
            file_bytes,
            media_type
        )

        # Step 2: AI detection
        ai_result = run_detection(file_path)

        # Step 3: Combine results
        return {
            "status": "completed",
            "media_type": media_type,
            "ai_status": ai_result.get("status", "unknown"),
            "verdict": ai_result.get(
                "prediction", "inconclusive"
            ),
            "authenticity_score": (
    round(100 - ai_result["confidence"], 2)
    if media_type in ["image", "video"]
    and ai_result.get("confidence") is not None
    and ai_result.get("status") == "completed"
    else (
        round(ai_result["confidence"], 2)
        if media_type == "audio"
        and ai_result.get("prediction") == "likely_bona_fide"
        and ai_result.get("confidence") is not None
        and ai_result.get("status") == "completed"
        else (
            round(100 - ai_result["confidence"], 2)
            if media_type == "audio"
            and ai_result.get("prediction") == "potentially_spoofed"
            and ai_result.get("confidence") is not None
            and ai_result.get("status") == "completed"
            else None
        )
    )
),
            "confidence": ai_result.get("confidence"),
            "file_hash": integrity_result.get("file_hash"),
            "explanation": [
                "Media type identified: " + media_type,
                "SHA-256 integrity hash calculated.",
                ai_result.get("findings", "No AI findings available.")
            ],
            "integrity": integrity_result,
            "ai_result": ai_result
        }

    except Exception as error:
        return {
            "status": "error",
            "media_type": media_type,
            "ai_status": "Analysis failed",
            "verdict": "inconclusive",
            "authenticity_score": None,
            "file_hash": None,
            "explanation": [str(error)]
        }

