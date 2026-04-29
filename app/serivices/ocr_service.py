import requests
from dotenv import load_dotenv
import os
import io

load_dotenv()

OCR_SERVICE_URL = os.getenv("OCR_SERVICE_URL")

class OCRService:
    def __init__(self):
        self.ocr_url = OCR_SERVICE_URL

    def _load_image_text(self, image_input):
        files = {
            'file': ('image.jpg', io.BytesIO(image_input), 'image/jpeg')
        }

        response = requests.post(f"{self.ocr_url}/idcard_extractor/idcard-info", files=files)

        if response.status_code != 200:
            raise ValueError("Failed to extract text from image")

        return response.json()

    def idcard_extract(self, image_input):
        text_data = self._load_image_text(image_input)

        rec_texts = text_data.get("extracted_text", [])

        user_info = {}

        for i, text in enumerate(rec_texts):
            if 'Familiyasi' in text:
                user_info['surname'] = rec_texts[i + 1]
                user_info['name'] = rec_texts[i + 3]
                user_info['patronymic'] = rec_texts[i + 5]
                user_info['date_of_birth'] = rec_texts[i + 8]
                user_info['gender'] = rec_texts[i + 9]
                user_info['date_of_issue'] = rec_texts[i + 12]
                user_info['date_of_expiry'] = rec_texts[i + 18]
                user_info['card_number'] = rec_texts[i + 19]
 
        return user_info