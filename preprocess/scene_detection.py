# preprocess/scene_detection.py
import cv2

def detect_scenes(path: str, threshold: float = 0.6, every_n_frames: int = 5):
    """
    Very simple scene detection:
    - Read frames
    - Compute histogram difference between consecutive frames
    - Mark a new 'scene' when the difference > threshold

    Returns: list of (scene_id, frame_index, time_seconds)
    """

    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        return []

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    prev_hist = None
    scenes = []

    frame_idx = 0
    scene_id = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_idx % every_n_frames == 0:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            hist = cv2.calcHist([gray], [0], None, [64], [0, 256])
            cv2.normalize(hist, hist)

            if prev_hist is not None:
                diff = cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA)
                # Higher diff -> more different
                if diff > threshold:
                    scene_id += 1  # new scene detected

            time_sec = frame_idx / fps
            scenes.append((scene_id, frame_idx, time_sec))
            prev_hist = hist

        frame_idx += 1

    cap.release()
    return scenes
