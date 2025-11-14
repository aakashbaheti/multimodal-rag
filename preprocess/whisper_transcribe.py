import os

def transcribe_audio(path: str):
    """
    Robust audio transcription for demo:
    - Tries Whisper
    - If anything goes wrong (empty audio, bad format, etc.), returns a safe placeholder
    """
    text = ""
    try:
        import whisper

        model = whisper.load_model("base")
        result = model.transcribe(path)
        text = (result.get("text") or "").strip()

        # If Whisper returns empty text, treat it as a failure and fall back
        if not text:
            raise ValueError("Empty transcript from Whisper")

    except Exception as e:
        # Fallback: safe placeholder so the app doesn't crash
        text = (
            "Placeholder transcript for the uploaded audio file. "
            "Whisper could not process this clip reliably, so this text is used for the demo."
        )

    # Simple neutral sentiment metadata to keep things consistent
    sentiment = "neutral"
    sentiment_score = 0.0

    return {
        "text": text,
        "metadata": {
            "modality": "audio",
            "source_file": os.path.basename(path),
            "sentiment": sentiment,
            "sentiment_score": sentiment_score,
        },
    }
