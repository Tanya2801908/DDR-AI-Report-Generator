import os

def create_html_report(report_text, image_folder):

    images = os.listdir(image_folder)

    # limit images to first 12
    images = images[:12]

    html = f"""
    <html>
    <head>
    <title>Detailed Diagnostic Report</title>

    <style>
    body {{
        font-family: Arial;
        margin: 40px;
    }}

    h1 {{
        color: #2c3e50;
    }}

    img {{
        border: 1px solid #ccc;
        padding: 5px;
        margin: 10px;
    }}
    </style>

    </head>

    <body>

    <h1>Detailed Diagnostic Report</h1>

    <h2>Generated Analysis</h2>
    <pre>{report_text}</pre>

    <h2>Inspection Evidence Images</h2>
    """

    for img in images:
        img_path = f"../extracted_images/{img}"
        html += f'<img src="{img_path}" width="400"><br><br>'
   
    html += "</body></html>"

    with open("output/ddr_report.html", "w") as f:
        f.write(html)

