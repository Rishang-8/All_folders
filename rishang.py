import io

from PyPDF2 import PdfReader
# from super_resolution import cartoon_upsampling_4x

import pytesseract
from PIL import Image
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

reader = PdfReader("record.pdf")
for page in reader.pages:
    for image in page.images:
        with open(image.name, "wb") as fp:
            fp.write(image.data)

        # large_image = cartoon_upsampling_4x('./image9.jpg', './image9_sp.png')

        # print(image.data)
        image_bytes = io.BytesIO(image.data)
        image = Image.open(image_bytes)

        # Extract text from the image using Tesseract OCR
        text = pytesseract.image_to_string(image)

        # Print the extracted text
        print(text)
        # fp.write(image.data)