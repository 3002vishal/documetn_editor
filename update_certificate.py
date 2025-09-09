import xml.etree.ElementTree as ET
import zipfile
import os
import sys
from docx2pdf import convert
import tempfile
import shutil

if len(sys.argv) < 3:
    print("Usage: python update_certificate.py <first_name> <second_name>")
    sys.exit(1)

first_name = sys.argv[1]
second_name = sys.argv[2]

# Load the XML file (unzipped DOCX should exist in temp_folder/word/document.xml)
tree = ET.parse("document.xml")
root = tree.getroot()

# Replace placeholders in <w:t> text nodes
for node in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
    if node.text == "Vishal":
        node.text = first_name
    if node.text == "Yadav":
        node.text = second_name

# Save modified XML back
tree.write("temp_folder/word/document.xml", encoding="utf-8", xml_declaration=True)

def create_docx_from_folder(folder_path, output_path):
    """Rebuilds a DOCX (ZIP) file from a folder"""
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as docx_zip:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                archive_name = os.path.relpath(file_path, folder_path)
                docx_zip.write(file_path, archive_name)

# Step 1: Create new DOCX
docx_file = "certificate_new.docx"
create_docx_from_folder("temp_folder", docx_file)
print("New DOCX created successfully:", docx_file)

# Step 2: Convert DOCX → PDF using docx2pdf
pdf_file = docx_file.replace(".docx", ".pdf")
try:
    convert(docx_file, pdf_file)
    print("New PDF created successfully:", pdf_file)
except Exception as e:
    print("Failed to create PDF:", e)
