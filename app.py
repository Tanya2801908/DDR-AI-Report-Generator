from extract_data import extract_text, extract_images
from generate_ddr import generate_ddr
from create_report import create_html_report

inspection_pdf = "input/Sample Report.pdf"
thermal_pdf = "input/Thermal Images.pdf"

print("Extracting text...")

inspection_text = extract_text(inspection_pdf)
thermal_text = extract_text(thermal_pdf)

print("Extracting images...")

images1 = extract_images(inspection_pdf, "extracted_images")
images2 = extract_images(thermal_pdf, "extracted_images")

print("Generating DDR...")

report = generate_ddr(inspection_text, thermal_text)

print("Creating report...")

create_html_report(report, "extracted_images")

print("✅ DDR report generated in output/ddr_report.html")
