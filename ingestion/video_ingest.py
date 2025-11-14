# ingestion/video_ingest.py
import cv2
from PIL import Image

from preprocess.scene_detection import detect_scenes
from preprocess.ocr import ocr_image  # we already have this

def ingest_video(path: str):
    """
    - Run simple scene detection
    - For each scene 'key frame', run OCR (or just snapshot)
    - Return chunks with scene metadata
    """
    scenes = detect_scenes(path, threshold=0.6, every_n_frames=10)
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0

    chunks = []

    for scene_id, frame_idx, time_sec in scenes:
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
        ret, frame = cap.read()
        if not ret:
            continue

        # Convert to PIL image
        pil_img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        # Reuse OCR pipeline on this frame
        # We'll add a small helper to ocr.py to handle PIL images cleanly:
        from preprocess.ocr import ocr_image_from_pil  # make sure this exists

        ocr_result = ocr_image_from_pil(pil_img)

        chunks.append({
            "text": ocr_result["text"],
            "metadata": {
                "modality": "video",
                "source_file": path,
                "scene_id": scene_id,
                "frame_index": frame_idx,
                "time_seconds": time_sec,
            },
        })

    cap.release()
    return chunks
