from preprocess.whisper_transcribe import transcribe_audio

def ingest_audio(path: str):
    return [transcribe_audio(path)]
