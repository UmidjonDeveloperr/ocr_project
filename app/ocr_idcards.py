from paddleocr import PaddleOCR

ocr = PaddleOCR(
    use_textline_orientation=True,  # updated param
    lang='en',
    device='gpu:0'
)

img_path = "/home/umidjon_unix/projects/ocr_project/images/image_id.png"

result = ocr.predict(img_path)

res = result[0] 

rec_texts = res['rec_texts']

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
 
print(user_info)