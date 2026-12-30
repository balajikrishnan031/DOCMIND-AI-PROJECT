import os
import sys
import subprocess
import time
import win32com.client
from pypdf import PdfReader, PdfWriter

print("=== STARTING INTERNSHIP REPORT PDF COMPILER (WORD-PARITY ENGINE) ===")

workspace_dir = r"e:\Docmind ai"
reports_dir = os.path.join(workspace_dir, "docs", "reports")
scripts_dir = os.path.join(workspace_dir, "docs", "report_scripts")
docx_path = os.path.join(reports_dir, "Balaji_Internship_Report.docx")
first_page_path = os.path.join(reports_dir, "Balaji_Report_FirstPage Copy.pdf")
final_pdf_path = os.path.join(reports_dir, "Balaji_Internship_Report.pdf")
temp_word_pdf = os.path.join(reports_dir, "temp_word_export.pdf")

# Step 1: Execute Word Report Compiler
print("Step 1: Compiling Word document (.docx)...")
try:
    subprocess.run([sys.executable, os.path.join(scripts_dir, "compile_word_report.py")], check=True)
    print("[OK] Word document generated successfully.")
except Exception as e:
    print(f"[ERROR] Failed to compile Word document: {e}")
    sys.exit(1)

# Step 2: Export Word Document to PDF via Word COM Automation
print("Step 2: Exporting Word document to PDF using Microsoft Word native engine...")
try:
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    
    abs_docx = os.path.abspath(docx_path)
    abs_temp_pdf = os.path.abspath(temp_word_pdf)
    
    if os.path.exists(abs_temp_pdf):
        try:
            os.remove(abs_temp_pdf)
        except Exception:
            pass
            
    doc = word.Documents.Open(abs_docx)
    doc.SaveAs(abs_temp_pdf, FileFormat=17) # 17 = wdFormatPDF
    doc.Close()
    word.Quit()
    print(f"[OK] Native Word PDF exported to: {temp_word_pdf}")
except Exception as e:
    print(f"[ERROR] Failed to export PDF from Word: {e}")
    sys.exit(1)

# Step 3: Merge First Page scanned cover + Word PDF (Page 2 onwards)
print("Step 3: Merging First Page Cover and Word PDF pages...")
try:
    writer = PdfWriter()
    
    # 1. First Page Cover
    if os.path.exists(first_page_path):
        r_first = PdfReader(first_page_path)
        p1 = r_first.pages[0]
        p1.scale_to(595.27, 841.89) # A4 points
        writer.add_page(p1)
        print("[OK] Appended official scanned Cover Page (Page 1).")
    else:
        print(f"[WARNING] First page not found at {first_page_path}, using Word page 1.")
        r_word_full = PdfReader(temp_word_pdf)
        writer.add_page(r_word_full.pages[0])

    # 2. Append Page 2 onwards from Word Export
    r_word = PdfReader(temp_word_pdf)
    total_word_pages = len(r_word.pages)
    print(f"[INFO] Exported Word document contains {total_word_pages} pages.")
    
    for i in range(1, total_word_pages):
        writer.add_page(r_word.pages[i])
        
    with open(final_pdf_path, "wb") as f_out:
        writer.write(f_out)
        
    print(f"[SUCCESS] Merged final internship report written to: {final_pdf_path}")
except Exception as e:
    print(f"[ERROR] Failed to merge PDF pages: {e}")
    sys.exit(1)

# Cleanup temporary PDF
if os.path.exists(temp_word_pdf):
    try:
        os.remove(temp_word_pdf)
    except Exception:
        pass

print("=== COMPILATION COMPLETE ===")
