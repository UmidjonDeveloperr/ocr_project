from paddleocr import PaddleOCR

ocr = PaddleOCR(
    use_textline_orientation=True,  # updated param
    lang='en',
    device='gpu:0'
)

img_path = "/home/umidjon_unix/projects/ocr_project/images/image1.png"

result = ocr.predict(img_path)


for res in result:
    print(res)
    res.print()
    res.save_to_img("/home/umidjon_unix/projects/ocr_project/images/output")
    res.save_to_json("/home/umidjon_unix/projects/ocr_project/images/output")
