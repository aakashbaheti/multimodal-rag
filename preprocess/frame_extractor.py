import cv2

def extract_frames(path: str, every_n_seconds: int = 5):
    vidcap = cv2.VideoCapture(path)
    fps = vidcap.get(cv2.CAP_PROP_FPS)
    frames = []
    if not fps:
        return frames
    frame_interval = int(fps * every_n_seconds)
    success, image = vidcap.read()
    count = 0
    frame_idx = 0
    while success:
        if count % frame_interval == 0:
            frames.append((frame_idx, image))
            frame_idx += 1
        success, image = vidcap.read()
        count += 1
    vidcap.release()
    return frames
