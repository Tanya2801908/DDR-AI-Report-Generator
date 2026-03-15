# AI DDR Report Generator

## Overview
This project builds an AI-based workflow that converts inspection reports and thermal image reports into a structured **Detailed Diagnostic Report (DDR)**.

The system automatically extracts observations and images from PDF documents and generates a client-ready diagnostic report summarizing property issues, possible causes, severity level, and recommended actions.

---

## Problem Statement
Inspection and thermal reports contain large amounts of unstructured information.  
It is often difficult to quickly identify key issues affecting a property.

This project aims to automate the process by building a system that:

- Reads inspection reports
- Reads thermal image reports
- Extracts observations and images
- Generates a structured **Detailed Diagnostic Report (DDR)**

---

## Workflow

```
Inspection Report PDF
        +
Thermal Report PDF
        ↓
Text Extraction (PyMuPDF)
        ↓
Image Extraction
        ↓
Data Processing
        ↓
DDR Report Generation
```

---

## Features

- Extracts text from inspection reports
- Extracts images from PDF documents
- Combines inspection and thermal data
- Generates a structured DDR report
- Produces a client-friendly output

---

## Output Structure

The generated DDR report includes the following sections:

1. Property Issue Summary  
2. Area-wise Observations  
3. Probable Root Cause  
4. Severity Assessment  
5. Recommended Actions  
6. Additional Notes  
7. Missing or Unclear Information  

---

## Technologies Used

- Python  
- PyMuPDF (PDF text and image extraction)  
- HTML (report generation)  
- Git & GitHub  

---

## Project Structure

```
DDR Project
│
├── app.py
├── extract_data.py
├── generate_ddr.py
├── create_report.py
├── requirements.txt
│
├── input
│   ├── inspection_report.pdf
│   └── thermal_report.pdf
│
├── extracted_images
└── output
    └── ddr_report.html
```

---

## How to Run

### Install dependencies

```
pip install pymupdf
```

### Run the project

```
python app.py
```

### Output

The generated DDR report will be saved in:

```
output/ddr_report.html
```

Open this file in a browser to view the final **Detailed Diagnostic Report**.

---

## Future Improvements

- Integrate Large Language Models for deeper reasoning
- Automatically map images to relevant observations
- Build a web interface where users upload reports and generate DDR automatically

---

## Author

**Tanya Nigam**  
Computer Science Graduate (AI & Data Science)

GitHub:  
https://github.com/Tanya2801908
