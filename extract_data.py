import fitz # type: ignore
import os

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        text += page.get_text()

    return text


def extract_images(pdf_path, output_folder):

    doc = fitz.open(pdf_path)

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    image_paths = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        images = page.get_images()

        for i, img in enumerate(images):
            xref = img[0]
            pix = fitz.Pixmap(doc, xref)

            img_name = f"img_{page_num}_{i}.png"
            img_path = os.path.join(output_folder, img_name)

            pix.save(img_path)
            image_paths.append(img_path)

    return image_paths
