import numpy as np
import cv2


def decode_image(file_bytes: bytes):
    """
    Convert raw uploaded bytes into an OpenCV BGR image (numpy array).
    Raises ValueError if the bytes can't be decoded as an image.
    """
    npimg = np.frombuffer(file_bytes, np.uint8)
    image = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("Could not decode image — file may be corrupted or not an image.")
    return image
