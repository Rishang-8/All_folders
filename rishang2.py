from PIL import Image
from pytesseract import pytesseract
import re
import pandas as pd
#Define path to tessaract.exe
path_to_tesseract = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

#Define path to image
path_to_image = 'image9_up.jpg'

#Point tessaract_cmd to tessaract.exe
pytesseract.tesseract_cmd = path_to_tesseract

#Open image with PIL
img = Image.open(path_to_image)

#Extract text from image
text = pytesseract.image_to_string(img)

# print(text)
physician_regex = re.compile("(?<=Electronically signed by: )[a-zA-Z .,_]+")
discharge_regex = re.compile("(?<=DISCHARGE MEDICATIONS:)([\n^]+[a-zA-Z].*)+")
date_regex = re.compile("\d{2}[/-]\d{2}[/-]\d{4}")
physician = physician_regex.search(text).group(0)
date = date_regex.search(text).group(0)
discharge = discharge_regex.search(text).group(0)

physician_regex_1 = re.compile("(?<=Electronically signed by: )[a-zA-Z .,_]+\d{2}[/-]\d{2}[/-]\d{4}")
physician_regex_name = physician_regex_1.search(text).group(0)
print("nbbjdnbjdnbjd : ",physician_regex_name)

desired_date = date_regex.search(text).group(0)
print(desired_date)


ans_dict = {
    "Allowed Provider Type" : physician.strip(),
    "Date of encounter" : date.strip(),
    "Discharge" : discharge.strip()
}
pd.DataFrame([ans_dict]).to_csv("result.csv",index=False)
# print(ans_dict)