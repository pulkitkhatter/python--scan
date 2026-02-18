from paddleocr import PaddleOCR
import numpy as np

# Initialize OCR engine (offline)
ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en"
)

def perform_ocr(pil_image):
    image_np = np.array(pil_image)
    result = ocr.ocr(image_np)

    text_output = ""

    if result and result[0]:
        for line in result[0]:
            text_output += line[1][0] + "\n"

    return text_output