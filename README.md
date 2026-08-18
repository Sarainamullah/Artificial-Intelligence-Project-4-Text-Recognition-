# Artificial-Intelligence-Project-4-Text-Recognition-
# Project 4: Image/Text Recognition (Basic)

A simple Python script that reads text out of images using **EasyOCR**,
a pre-trained Optical Character Recognition (OCR) library.

## What it does

Give it any image containing text (a scanned receipt, a sign, a
screenshot, a document photo) and it will:
1. Detect where the text is in the image
2. Read and extract that text
3. Print the recognized text along with a confidence score

## How it works

Instead of training an AI model from scratch, this project uses
**EasyOCR** — a library already trained on millions of text samples.
We simply call its functions and it handles all the recognition logic.

```python
import easyocr

reader = easyocr.Reader(['en'])       # load the pre-trained model
result = reader.readtext('image.jpg')  # run recognition
```

Each result returned by the model includes:
- **Text** — what was read
- **Confidence score** — how sure the model is (e.g. 92%)
- **Bounding box** — where in the image the text was found

## Setup

```bash
pip install easyocr pillow
```

> Note: EasyOCR requires Python 3.10–3.13. If you're on a newer
> version (e.g. Python 3.14), install an older Python version
> alongside it and run: `py -3.12 -m pip install easyocr pillow`

## Usage

1. Place an image containing text in the project folder
2. Update `IMAGE_PATH` in `text_recognition.py` if needed
3. Run:

```bash
python text_recognition.py
```

## Example Output

```
Model load ho raha hai (pehli dafa thora time lagega)...
'sample_image.jpg' se text nikala ja raha hai...

===== Recognized Text =====

Text     : HELLO WORLD 123
Confidence: 75.52%
------------------------------
```

## Key Skills Demonstrated

- Using pre-trained AI/ML libraries (EasyOCR)
- Understanding and interpreting model outputs (labels, confidence
  scores, bounding boxes)
- Basic image-to-text pipeline design

## Tech Stack

- Python
- EasyOCR (built on PyTorch)
