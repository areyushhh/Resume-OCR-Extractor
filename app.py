# This demo uses pytesseract if available; otherwise performs simple text read fallback.
import sys, json
def extract_plain(path):
    try:
        from PIL import Image
        import pytesseract
        text = pytesseract.image_to_string(Image.open(path))
    except Exception as e:
        text = open(path,'rb').read().decode('latin1',errors='ignore')[:1000]
    print(json.dumps({'preview':text[:1000]}))
if __name__=='__main__':
    if len(sys.argv)<2:
        print('Usage: python app.py resume.pdf_or_image')
    else:
        extract_plain(sys.argv[1])
