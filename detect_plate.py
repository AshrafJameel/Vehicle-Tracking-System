import easyocr
import re

# Initialize EasyOCR once
reader = easyocr.Reader(['en'])


def detect_number(image_path):

    # Read text from image
    result = reader.readtext(image_path)

    full_text = ""

    print("\nDetected Text:")

    for item in result:
        print(item[1])
        full_text += item[1] + " "

    # Convert to uppercase
    full_text = full_text.upper()

    # Remove spaces
    full_text = full_text.replace(" ", "")

    # Remove special characters
    full_text = re.sub(r'[^A-Z0-9]', '', full_text)

    print("\nCleaned Text:", full_text)

    # Indian vehicle number pattern
    pattern = r'[A-Z]{2}[0-9]{1,2}[A-Z]{1,3}[0-9]{4}'

    match = re.search(pattern, full_text)

    if match:
        vehicle_number = match.group()
        print("Vehicle Number Found:", vehicle_number)
        return vehicle_number

    print("Vehicle Number Not Found")
    return None


# Test the OCR directly
if __name__ == "__main__":

    image = "static/uploads/test.jpg"

    number = detect_number(image)

    print("\nFinal Result:", number)