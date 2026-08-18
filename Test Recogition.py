"""
Project 4: Text Recognition (OCR) - Basic
-------------------------------------------
This script extracts text from any image (e.g. a scanned receipt,
a sign board, or a photo of a document) using EasyOCR - a
pre-trained Optical Character Recognition library.

We don't train any AI model ourselves - EasyOCR is already trained
on millions of text samples, so we just call its functions.

How to run:
    pip install easyocr pillow
    python text_recognition.py
"""

import easyocr


def recognize_text(image_path):
    """
    Takes an image path and extracts all text found in it.

    Steps:
    1. Load the EasyOCR reader (first run downloads a small
       pre-trained model, so it may take a moment)
    2. Pass the image to the reader
    3. The reader returns a list of (bounding_box, text, confidence)
    """

    # STEP 1: Create the reader - 'en' means recognize English text
    # gpu=False since most laptops don't have a dedicated GPU
    print("Loading model (first run may take a moment)...")
    reader = easyocr.Reader(['en'], gpu=False)

    # STEP 2: Extract text from the image
    print(f"Extracting text from '{image_path}'...\n")
    results = reader.readtext(image_path)

    # STEP 3: Display the results clearly
    if not results:
        print("No text found in this image.")
        return

    print("===== Recognized Text =====\n")
    for detection in results:
        bbox, text, confidence = detection
        # bbox        = location of the text in the image (coordinates)
        # text        = the text that was read
        # confidence  = how sure the model is (0 to 1)

        print(f"Text       : {text}")
        print(f"Confidence : {confidence * 100:.2f}%")
        print("-" * 30)


if __name__ == "__main__":
    # Set your image path here
    IMAGE_PATH = "sample_image.jpg"
    recognize_text(IMAGE_PATH)