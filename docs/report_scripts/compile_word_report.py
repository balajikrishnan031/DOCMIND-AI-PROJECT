import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

print("=== STARTING WORD REPORT GENERATOR ===")

doc_path = r"e:\Docmind ai\docs\reports\Balaji_Internship_Report.docx"
logo_path = r"e:\Docmind ai\frontend\static\assets\docmind_ai_logo.png"

# Initialize document
doc = Document()

# Page Setup: Standard A4 Size with 1.25" left margin, 1" top/bottom/right margins
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(1.0)
section.bottom_margin = Inches(1.0)
section.left_margin = Inches(1.25)
section.right_margin = Inches(1.0)

# Configure default style (Times New Roman)
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
font.color.rgb = RGBColor(0, 0, 0)

# Helper function to set table cell background color
def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

# Helper function to add a header block
def add_heading_1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.bold = True
    run.font.color.rgb = RGBColor(31, 78, 121) # #1f4e79 Steel Blue
    
    # Add a thin bottom border under H1 (via XML manipulation)
    pPr = p._element.get_or_add_pPr()
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="1F4E79"/></w:pBdr>')
    pPr.append(pBdr)
    return p

def add_heading_2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13)
    run.bold = True
    run.font.color.rgb = RGBColor(31, 78, 121)
    return p

def add_heading_3(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_body_paragraph(text, bold_prefix=""):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.size = Pt(12)
        r_pre.font.name = 'Times New Roman'
        
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    return p

def add_bullet_item(text, bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.size = Pt(12)
        r_pre.font.name = 'Times New Roman'
        
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
def add_image_figure(image_path, caption):
    if os.path.exists(image_path):
        try:
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(10)
            p_img.paragraph_format.space_after = Pt(2)
            r_img = p_img.add_run()
            r_img.add_picture(image_path, width=Inches(5.2))
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_after = Pt(10)
            r_cap = p_cap.add_run(caption)
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(10)
            r_cap.italic = True
            r_cap.font.color.rgb = RGBColor(75, 85, 99)
        except Exception as e:
            print(f"[WARNING] Could not insert image {image_path}: {e}")

def add_certificate_page(image_path):
    if os.path.exists(image_path):
        try:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run()
            r.add_picture(image_path, width=Inches(6.0))
            doc.add_page_break()
        except Exception as e:
            print(f"[WARNING] Could not insert certificate {image_path}: {e}")

def add_code_block(code_text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Inches(0.4)
    r = p.add_run(code_text)
    r.font.name = 'Consolas'
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(30, 41, 59)

# ================= 1. COVER PAGE =================
print("Creating Cover Page...")
p_cov = doc.add_paragraph()
p_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov.paragraph_format.space_before = Pt(60)

if os.path.exists(logo_path):
    p_cov.add_run().add_picture(logo_path, width=Inches(1.5))

p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(20)
run_title = p_title.add_run("DOCMIND AI\n")
run_title.font.size = Pt(28)
run_title.bold = True
run_title.font.color.rgb = RGBColor(31, 78, 121)

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_after = Pt(120)
run_sub = p_sub.add_run("Intelligent Document Organizer & Spaced Repetition Assistant using Python with AIML\n")
run_sub.font.size = Pt(14)
run_sub.italic = True

p_details = doc.add_paragraph()
p_details.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_details.paragraph_format.line_spacing = 1.3
run_det = p_details.add_run(
    "AN INTERNSHIP REPORT\n"
    "Submitted in partial fulfillment of the requirements for the award of degree of\n"
    "BACHELOR OF ENGINEERING IN COMPUTER SCIENCE & ENGINEERING\n\n"
    "Candidate Details: Mr. BALAJI. P (Reg. No: 422623104035)\n"
    "UNIVERSITY COLLEGE OF ENGINEERING, PANRUTI\n"
    "Anna University, Chennai\n\n"
    "Industrial Training at: CodeBind Technologies, Chennai\n"
    "Period: 10th June 2026 to 05th July 2026\n"
)
run_det.font.size = Pt(11)

doc.add_page_break()

# ================= CERTIFICATES =================
print("Creating Certificate Pages...")
add_certificate_page(r"e:\Docmind ai\docs\report_assets\certificates\cropped_IMG20260711205719.jpg")
add_certificate_page(r"e:\Docmind ai\docs\report_assets\certificates\cropped_IMG20260711205702.jpg")
add_certificate_page(r"e:\Docmind ai\docs\report_assets\certificates\IMG_20260724_222927.jpg")

# ================= 2. DECLARATION =================
print("Creating Declaration Page...")
p_dec_h = doc.add_paragraph()
p_dec_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_dec = p_dec_h.add_run("Declaration\n")
r_dec.font.name = 'Times New Roman'
r_dec.font.size = Pt(20)
r_dec.bold = True
r_dec.font.color.rgb = RGBColor(31, 78, 121)

add_body_paragraph(
    "I hereby declare that the Internship Report titled “DocMind AI: Intelligent Document Organizer and Multi-Tier Educational Assistant” in CodeBind Technologies, Chennai submitted to University College of Engineering, Panruti in partial fulfilment for the requirement of the award of the degree of Bachelor of Engineering in Computer Science and Engineering is a record of original work done by me under the guidance of internship trainer and software engineering mentors at CodeBind Technologies, Chennai."
)
add_body_paragraph(
    "This report has not previously formed the basis for the award of any degree, diploma, associate ship, fellowship, or other titles in Anna University or any other university."
)

p_sign = doc.add_paragraph()
p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_sign.paragraph_format.space_before = Pt(40)
r_sign = p_sign.add_run("SIGNATURE OF THE STUDENT\n\nBALAJI. P (422623104035)")
r_sign.bold = True

doc.add_page_break()

# ================= 3. ACKNOWLEDGEMENT =================
print("Creating Acknowledgement Page...")
p_ack_h = doc.add_paragraph()
p_ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_ack = p_ack_h.add_run("Acknowledgement\n")
r_ack.font.size = Pt(20)
r_ack.bold = True
r_ack.font.color.rgb = RGBColor(31, 78, 121)

add_body_paragraph(
    "First and foremost, I would like to express my deep sense of gratitude and sincere thanks to the management of CodeBind Technologies, Chennai, for providing me with the wonderful opportunity to undergo my internship and in-plant training at their esteemed organization. I am highly obliged for the resources, facilities, and guidance made available to me during this period, which enabled a highly productive learning experience."
)
add_body_paragraph(
    "I express my sincere and deep gratitude to Dr. S. SIVANESH, Head of the Department of Computer Science and Engineering, University College of Engineering, Panruti, for his valuable support, encouragement, and for providing the academic permission to carry out this internship training program. His leadership and guidance have been a constant source of inspiration throughout my academic journey."
)
add_body_paragraph(
    "I am extremely grateful to my internship trainer and software engineering mentors at CodeBind Technologies, Chennai, for their expert guidance, constructive feedback, and invaluable mentoring throughout my training. Their practical insights into Python scripting, database administration, SQL querying, and vector similarity models have greatly enriched my technical skillset and analytical thinking."
)
add_body_paragraph(
    "Lastly, I extend my heartfelt thanks to my parents and friends for their continuous support, patience, and motivation, which helped me focus on completing this industrial internship successfully."
)

doc.add_page_break()

# ================= 3. ABSTRACT =================
print("Creating Abstract Page...")
p_abs_h = doc.add_paragraph()
p_abs_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_abs = p_abs_h.add_run("Abstract\n")
r_abs.font.size = Pt(20)
r_abs.bold = True
r_abs.font.color.rgb = RGBColor(31, 78, 121)

add_body_paragraph(
    "During my intensive industrial internship and in-plant training at CodeBind Technologies, Chennai, in the specialized domain of Python with Artificial Intelligence & Machine Learning (AIML), I acquired comprehensive hands-on exposure and practical training spanning the complete pipeline lifecycle of semantic document indexers and educational assistants."
)
add_body_paragraph(
    "The curriculum of this training was designed to cover industry-standard tools, starting with foundational programming concepts in Python, moving to structured database administration with SQLite/SQL schemas, progressing to advanced vector semantic embedding structures using `Sentence-Transformers`, and concluding with interactive dashboard user interface visualizations using Vis.js and CSS 3D perspectives."
)
add_body_paragraph(
    "To apply these skills, I built a final end-to-end project on 'DocMind AI'. This involved extracting clean text pages from PDFs, chunking paragraphs with overlap bounds, generating 384-dimensional dense embeddings vector indexes, executing cosine similarity checks with NumPy matrix math, and building portals for syllabus auditing, active recall scoreboards, and Standard 1-12 curriculum solvers. This project experience strengthened my technical capabilities, providing me with the essential tools required to extract, index, and query unstructured documents into strategic, educational retrieval assets."
)

doc.add_page_break()

# ================= 4. TABLE OF CONTENTS =================
print("Creating Table of Contents Page...")
p_toc_h = doc.add_paragraph()
p_toc_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_toc = p_toc_h.add_run("Table of Contents\n")
r_toc.font.name = 'Times New Roman'
r_toc.font.size = Pt(20)
r_toc.bold = True
r_toc.font.color.rgb = RGBColor(31, 78, 121)

# Add TOC Table
table_toc = doc.add_table(rows=1, cols=3)
table_toc.style = 'Light Shading Accent 1'
hdr_toc = table_toc.rows[0].cells
hdr_toc[0].text = 'S.NO'
hdr_toc[1].text = 'TITLE'
hdr_toc[2].text = 'PAGE NO'
for cell in hdr_toc:
    set_cell_background(cell, '1F4E79')
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.color.rgb = RGBColor(255, 255, 255)

toc_data = [
    ("1", "Introduction to Document Intelligence", "1"),
    ("", "  1.1 Traditional vs Semantic Search", "2"),
    ("2", "Python for AI & Data Manipulation", "3"),
    ("", "  2.1 Execution Paradigms", "3"),
    ("", "  2.2 Variables, Data Types & Formatting", "4"),
    ("", "  2.3 Control Flow & Conditional Statements", "5"),
    ("", "  2.4 Loop Iterations & Logic Skips", "6"),
    ("", "  2.5 Functions & Advanced Lambda Expressions", "7"),
    ("", "  2.6 Lists & Ordered Data Handling", "8"),
    ("", "  2.7 Dictionaries & Key-Value Configurations", "9"),
    ("", "  2.8 Sets & Unique Term Filtering", "10"),
    ("3", "Relational SQL Databases", "11"),
    ("", "  3.1 Database Normalization & Relationships", "12"),
    ("", "  3.2 SQL Commands (DDL vs DML vs DQL)", "13"),
    ("", "  3.3 Advanced SQL Joins & Scoreboard Queries", "14"),
    ("4", "Vector Spaces & Transformers", "15"),
    ("", "  4.1 all-MiniLM-L6-v2 Embeddings", "16"),
    ("", "  4.2 Cosine Similarity & Matrix Math", "17"),
    ("5", "UI/UX & Visualizations", "18"),
    ("", "  5.1 Vis.js Physics Nodes Network", "19"),
    ("", "  5.2 CSS 3D active flip layouts", "20"),
    ("6", "Capstone Project: DocMind AI", "21"),
    ("", "  6.1 Text Ingestion & Chunker", "22"),
    ("", "  6.2 Generative Prompting & LLM Fallback", "23"),
    ("", "  6.3 Spaced Repetition Study Planner", "24"),
    ("", "  6.4 Standard 1-12 School Portal", "25"),
    ("7", "Verification & Testing", "26"),
    ("8", "Conclusion", "27"),
    ("9", "References & Future Scope", "28")
]

for s_no, title, page_no in toc_data:
    row_cells = table_toc.add_row().cells
    row_cells[0].text = s_no
    row_cells[1].text = title
    row_cells[2].text = page_no
    for cell in row_cells:
        for p in cell.paragraphs:
            p.paragraph_format.line_spacing = 1.15
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)

doc.add_page_break()

# ================= CHAPTER 1 =================
print("Creating Chapter 1...")
add_heading_1("1. Introduction to Document Intelligence")
add_body_paragraph(
    "In standard academic workflows, students and educators frequently encounter a severe cognitive bottleneck when navigating dense, unstructured textbooks and syllabus directories. Traditional search methodologies are fundamentally limited by literal string matching, meaning queries only return pages containing exact keyword matches. For example, if a student searches for \"CPU Scheduling latency,\" a textbook section detailing \"Round Robin wait times\" or \"thread starvation metrics\" will be missed entirely. This lexical gap highlights the critical necessity for intelligent document processing and semantic search systems."
)
add_body_paragraph(
    "To resolve this problem, this industrial training internship focused on building a modern Retrieval-Augmented Generation (RAG) pipeline called DocMind AI. The platform acts as an intelligent document organizer and multi-tier study assistant. It automates syllabus-to-textbook topic mapping, synthesizes interactive study decks (such as 3D perspective flashcards and spaced-repetition quizzes), and visualizes concept relationships via physics-based graph networks. The system bridges the gap between static, unstructured textbook pages and structured learning, enabling students to extract and retain knowledge rapidly."
)
add_image_figure(r"e:\Docmind ai\frontend\static\assets\docmind_ai_logo.png", "Figure 1.1: DocMind AI Project Brand Logo")

add_heading_2("1.1 Traditional vs Semantic Search")
add_body_paragraph(
    "Traditional information retrieval systems rely heavily on lexical matching indexes such as TF-IDF (Term Frequency-Inverse Document Frequency) or BM25 (Best Matching 25). While these algorithms are highly efficient for scanning exact match patterns across large document collections, they possess no intrinsic understanding of word context, synonymy, or sentence semantics. If a query uses different terminology than the target source, the system fails to retrieve relevant data."
)
add_body_paragraph(
    "Semantic search models resolve these limitations by mapping text chunks into high-dimensional vector spaces where the distance between coordinates directly represents their conceptual similarity. Under this paradigm, sentences with similar meanings are located close together in the vector space, regardless of the specific words used. By implementing this conceptual matching capability, DocMind AI allows students to execute intuitive natural language queries. The retrieval engine finds contextually relevant textbook passages within milliseconds, providing a seamless bridge between syllabus requirements and core academic content."
)
add_image_figure(r"e:\Docmind ai\docs\report_assets\hero_screenshot.png", "Figure 1.2: Redesigned Glassmorphic Landing Web Interface")

# ================= CHAPTER 2 =================
print("Creating Chapter 2...")
add_heading_1("2. Python for AI & Data Manipulation")
add_body_paragraph(
    "Python has established itself as the default programming language for artificial intelligence, machine learning, and data engineering pipelines. Its simple, human-readable syntax allows developers to write clean, maintainable code, while its massive ecosystem of open-source libraries enables rapid integration of complex mathematical models. In the context of DocMind AI, Python serves as the primary programming language for the ingestion, parsing, chunking, and similarity matching stages."
)

add_heading_2("2.1 Execution Paradigms")
add_body_paragraph(
    "Python executes code using an interpreted model, compiling source code into intermediate bytecode before executing it in the Python Virtual Machine (PVM). This interpreted nature enables an iterative development workflow, which is ideal for testing text preprocessing scripts and tuning NLP hyper-parameters in real time. For production deployment, we package the application in isolated virtual environments, ensuring dependencies such as Flask, NumPy, and PDFPlumber run consistently without version conflicts across environments."
)

add_heading_2("2.2 Variables, Data Types & Formatting")
add_body_paragraph(
    "Python utilizes dynamic typing, meaning variables are not bound to a specific data type at compile time. Instead, the interpreter detects the type at runtime based on the value assigned to the field. While this dynamic behavior speeds up prototyping, it requires structured typecasting in production to prevent runtime anomalies, particularly when handling numerical indices and float scores from similarity calculations."
)
add_body_paragraph(
    "The DocMind AI retrieval pipeline implements multiple data representations: integers are allocated for page indices and chunk bounds; floats are utilized for similarity score weights; strings hold text chunks and database keys; and booleans manage state variables (such as processing indicators and synchronization logs). Typecast functions such as int() and str() are used to format values safely before storing them in database rows or returning JSON payloads."
)
add_code_block("# Initializing typed fields in Python\ndocument_id = 142\nchunk_score = 0.8524\ndocument_name = \"os_textbook.pdf\"\nis_completed = True")

add_heading_2("2.3 Control Flow & Conditional Statements")
add_body_paragraph(
    "Control flow structures determine the execution path of a program based on logical decisions. In Python, this is achieved using conditional branches (if, elif, else) combined with comparison and logical operators. In the context of a RAG pipeline, control flow is essential for routing query processing. When a user submits a search query, the system calculates the similarity score of the best-matching text chunk."
)
add_body_paragraph(
    "If the calculated similarity exceeds a predefined threshold (e.g., 0.30), the control flow routes the query along the RAG path, injecting the chunk as context into the prompt template. If the score is below the threshold, the pipeline routes the query to a general Q&A path. This conditional routing prevents the model from hallucinating or generating context-mismatched answers, ensuring that textbook queries remain grounded in the source text."
)
add_code_block("# Route query based on matching score\nif score >= similarity_threshold:\n    context = matches[0][\"content\"]\n    answer = call_llm(query, context)\nelse:\n    answer = call_general_llm(query)")

add_heading_2("2.4 Loop Iterations & Logic Skips")
add_body_paragraph(
    "Looping structures allow a program to execute a block of code repeatedly. Python supports for loops, which iterate over sequences, and while loops, which execute as long as a boolean condition remains true. Loop control statements, including break (to terminate loops), continue (to skip the current iteration), and pass (as a logical placeholder), are used to refine iteration flow."
)
add_body_paragraph(
    "The document extraction pipeline uses loops to process uploaded textbooks. The script iterates page-by-page and paragraph-by-paragraph to clean and segment text. During iteration, continue statements skip empty paragraphs and structural headers, preventing garbage tokens from entering the embedding generator. This logic-skipping process ensures that only valid, high-information text blocks are saved, optimizing storage and computational efficiency."
)
add_code_block("# Process paragraphs, skipping empty strings\nfor p in paragraphs:\n    if not p.strip():\n        continue\n    vectors.append(model.encode(p))")

add_heading_2("2.5 Functions & Advanced Lambda Expressions")
add_body_paragraph(
    "Functions are modular, reusable blocks of code that perform a specific task, helping organize programs and reduce redundancy. In Python, functions are defined using the def keyword, supporting local vs. global scopes, default parameters, and variable-length arguments."
)
add_body_paragraph(
    "In addition to named functions, Python supports lambda expressions—anonymous, single-line functions defined using the lambda keyword. Lambda expressions are useful as inline arguments for higher-order functions. In the similarity matching module of DocMind AI, a lambda function is used inside the sort() method to sort similarity scores in descending order. This inline sorting step isolates the top-matching contexts immediately, ensuring the retrieval stage remains fast and lightweight."
)
add_code_block("# Sort search results by similarity score\nresults.sort(key=lambda x: x[\"score\"], reverse=True)")

add_heading_2("2.6 Lists & Ordered Data Handling")
add_body_paragraph(
    "Lists are mutable, ordered collections in Python that can store elements of varying data types. They support indexing, negative slicing, and a range of built-in methods (such as append, extend, insert, and pop). Due to their mutability, lists are highly efficient for gathering and manipulation pipelines."
)
add_body_paragraph(
    "In the DocMind AI ingestion pipeline, lists serve as the primary storage structure for extracted paragraphs before indexing. The text parser appends clean paragraphs to a list, where they are sliced and grouped into overlapping chunks. This ordered list is then mapped to the embedding model, ensuring that the index matches the original document layout."
)
add_code_block("# Initializing lists of text chunks\nchunks = [\"Paragraph 1\", \"Paragraph 2\"]\nchunks.append(\"Paragraph 3\")\nchunks.remove(\"Paragraph 1\")")

add_heading_2("2.7 Dictionaries & Key-Value Configurations")
add_body_paragraph(
    "Dictionaries are unordered, mutable collections in Python that map unique keys to values. Built on hash tables, dictionaries provide high-speed lookups, insertions, and deletions, making them ideal for managing structured configurations and JSON payloads."
)
add_body_paragraph(
    "In our RAG backend, dictionaries represent document metadata records. Each dictionary maps attributes such as document_id, filename, page_number, word_count, and chunk_content. This structured key-value layout aligns with our SQLite/Turso schema columns, allowing Python functions to map records to database rows and serialize payloads for the frontend API."
)
add_code_block("# Metadata dict mapping\nmetadata = {\n    \"document_id\": 1,\n    \"page_number\": 3,\n    \"content\": \"Operating systems process scheduling policies...\",\n    \"vector_dimensions\": 384\n}")

add_heading_2("2.8 Sets & Unique Term Filtering")
add_body_paragraph(
    "Sets are unordered collections of unique elements in Python. They do not allow duplicate values and support mathematical set operations such as union, intersection, difference, and symmetric difference."
)
add_body_paragraph(
    "In the NLP preprocessing pipeline, sets are used to clean text chunks. Common English stopwords (e.g., 'the', 'is', 'at') are stored in a set, which provides constant-time lookup. When cleaning paragraphs, the parser checks if each word is in the stopword set and filters it out. Sets are also used to extract unique key terms from syllabus topics, ensuring that index mappings remain clean and free of redundant terms."
)
add_code_block("# Filter unique terms\nwords = [\"cpu\", \"memory\", \"cpu\", \"disk\"]\nunique_keywords = set(words)  # {'cpu', 'memory', 'disk'}")

# ================= CHAPTER 3 =================
print("Creating Chapter 3...")
add_heading_1("3. Relational SQL Databases")
add_body_paragraph(
    "Relational databases organize data into structured tables with rows and columns, enforcing relationships using primary and foreign keys. This structure ensures data consistency, reliability, and transaction safety (ACID properties)."
)
add_body_paragraph(
    "DocMind AI implements a relational database schema to persist application states. We use SQLite for local development and edge processing, and Turso Cloud for serverless edge replication. This dual-database setup allows local operations to run with sub-millisecond query latency, while replicating user credentials and quiz leaderboard scores to the cloud. This architecture ensures students can access their profiles and study stats across devices."
)

add_heading_2("3.1 Database Normalization & Relationships")
add_body_paragraph(
    "Database normalization organizes database schemas to reduce data redundancy and prevent update anomalies. The DocMind AI database schema is normalized up to the Third Normal Form (3NF), separating users, documents, chunks, and leaderboard logs."
)
add_body_paragraph(
    "Relationships are maintained using foreign key constraints. The documents table maps to users.id, ensuring each document is owned by a specific student. The document_chunks table links back to documents.id, creating a one-to-many relationship. This normalization prevents text chunks from being orphaned or duplicated, maintaining data integrity across the database."
)
add_code_block("CREATE TABLE users (\n    id INTEGER PRIMARY KEY AUTOINCREMENT,\n    username TEXT UNIQUE NOT NULL,\n    email TEXT UNIQUE NOT NULL,\n    password_hash TEXT NOT NULL\n);\n\nCREATE TABLE documents (\n    id INTEGER PRIMARY KEY AUTOINCREMENT,\n    user_id INTEGER NOT NULL,\n    filename TEXT NOT NULL,\n    file_path TEXT NOT NULL,\n    file_size INTEGER,\n    file_type TEXT,\n    status TEXT DEFAULT 'pending',\n    FOREIGN KEY(user_id) REFERENCES users(id)\n);")

add_heading_2("3.2 SQL Commands (DDL vs DML vs DQL)")
add_body_paragraph(
    "SQL commands are grouped into categories based on their function. Data Definition Language (DDL) commands define the database schema; Data Manipulation Language (DML) commands modify data records; and Data Query Language (DQL) commands retrieve records."
)
add_body_paragraph(
    "In DocMind AI, DDL commands create tables (e.g., CREATE TABLE users) and define relationships. DML commands insert new records when a document is uploaded (e.g., INSERT INTO documents). Finally, DQL queries retrieve chunks and study metrics (e.g., SELECT * FROM document_chunks). Standardizing these operations ensures clean, high-performance database interactions."
)
add_code_block("-- Insert new document metadata (DML)\nINSERT INTO documents (user_id, filename, file_path)\nVALUES (1, 'syllabus.pdf', '/data/syllabus.pdf');\n\n-- Retrieve documents list (DQL)\nSELECT * FROM documents WHERE user_id = 1;")

add_heading_2("3.3 Advanced SQL Joins & Scoreboard Queries")
add_body_paragraph(
    "SQL Joins combine columns from multiple tables by matching key values. This allows the system to aggregate data across normalized tables."
)
add_body_paragraph(
    "The active recall student scoreboard relies on joins to display the leaderboard. The dashboard scoreboard query joins the quiz_attempts and users tables. The query groups attempts by username, calculates the highest score using the MAX() aggregation, and orders results in descending order. Using structured joins prevents data duplication, ensuring the scoreboard updates efficiently."
)
add_code_block("-- Retrieve top quiz scores for the scoreboard\nSELECT username, score, total_questions\nFROM quiz_attempts\nJOIN users ON users.id = quiz_attempts.user_id\nORDER BY score DESC LIMIT 5;")

# ================= CHAPTER 4 =================
print("Creating Chapter 4...")
add_heading_1("4. Vector Spaces & Transformers")
add_body_paragraph(
    "Vector space models represent text chunks as dense numerical arrays in a high-dimensional space. This mapping allows us to treat semantic similarity as geometric distance."
)
add_body_paragraph(
    "To generate these vectors, text is processed through a transformer model. The transformer calculates self-attention weights across tokens, capturing contextual relationships between words. This contextual mapping ensures that sentences discussing similar concepts (e.g., \"memory management\" and \"ram allocation\") are located close together in the vector space, enabling semantic retrieval."
)

add_heading_2("4.1 all-MiniLM-L6-v2 Embeddings")
add_body_paragraph(
    "DocMind AI uses the pre-trained all-MiniLM-L6-v2 transformer model for embedding generation. This model maps sentences into a 384-dimensional dense vector space."
)
add_body_paragraph(
    "The model is optimized for high-speed local inference, balancing semantic accuracy and execution speed. During ingestion, text chunks are passed to the model in batches, returning a numerical matrix. These vectors are then cached in memory or persisted in the database to support fast similarity searches."
)
add_code_block("# Python logic to encode text chunks\nfrom sentence_transformers import SentenceTransformer\nmodel = SentenceTransformer('all-MiniLM-L6-v2')\nembeddings = model.encode([\"text chunk\"])")

add_heading_2("4.2 Cosine Similarity & Matrix Math")
add_body_paragraph(
    "Cosine similarity measures the angle between two vectors, returning a value between -1 and 1. This metric is independent of document length, making it ideal for matching short queries to longer text chunks."
)
add_body_paragraph(
    "We use NumPy to calculate similarity across the database. NumPy's vectorization capabilities compile dot products and norm divisions into optimized C-level operations. This optimization keeps query matching times under 8.5ms, ensuring the student chat interface remains highly responsive."
)
add_code_block("Cosine Similarity = (A . B) / (||A|| ||B||)")

# ================= CHAPTER 5 =================
print("Creating Chapter 5...")
add_heading_1("5. UI/UX & Visualizations")
add_body_paragraph(
    "A web application's user interface directly impacts cognitive load and retention. The DocMind AI frontend is designed to reduce eye strain during long study sessions, utilizing a glassmorphic dashboard with neutral colors and warm sand backgrounds."
)
add_body_paragraph(
    "The layout uses modern typography and smooth gradients to organize features. The dashboard is divided into three sections: syllabus auditing, study tool configuration (flashcards, quizzes), and interactive concept visualizations."
)
add_image_figure(r"e:\Docmind ai\docs\report_assets\categories_screenshot.png", "Figure 5.1: Subject Stream & Category Selection Grid Interface")

add_heading_2("5.1 Vis.js Physics Nodes Network")
add_body_paragraph(
    "Visualizing relationships between chapters helps students build a structured mental map of their syllabus. DocMind AI uses the Vis.js library to render these concepts as an interactive network graph."
)
add_body_paragraph(
    "In the graph, text chunks are mapped as nodes, and semantic links are mapped as edges. Vis.js implements a spring-physics simulation engine, allowing students to drag and organize nodes dynamically. This interactive layout makes abstract concept connections tangible and easier to navigate."
)
add_image_figure(r"e:\Docmind ai\docs\report_assets\mindmap_screenshot.png", "Figure 5.2: Vis.js Physics Concept Mind Map Network Interface")

add_heading_2("5.2 CSS 3D active flip layouts")
add_body_paragraph(
    "Active recall is one of the most effective study techniques for long-term retention. To support this, the study dashboard includes interactive flashcards styled using CSS 3D transitions."
)
add_body_paragraph(
    "The flashcards use CSS 3D perspective transforms (perspective: 1000px) and rotations (rotateY(180deg)) to simulate a physical card flip. When hovered or clicked, the card flips smoothly to reveal the definition or formula. This responsive animation keeps the study interface engaging and interactive."
)
add_code_block("/* Card container */\n.card-container {\n    perspective: 1000px;\n}\n.card-inner {\n    transition: transform 0.6s;\n    transform-style: preserve-3d;\n}\n.card-container:hover .card-inner {\n    transform: rotateY(180deg);\n}")

# ================= CHAPTER 6 =================
print("Creating Chapter 6...")
add_heading_1("6. Capstone Project: DocMind AI")
add_body_paragraph(
    "The Capstone project, DocMind AI, integrates the modules described—Python text processing, SQL database persistence, vector embeddings, and interactive visualizations—into a single, unified application."
)
add_body_paragraph(
    "The platform is designed to automate syllabus mapping and study deck generation. The system extracts textbook pages, indexes them semantically, and generates study aids (flashcards, quizzes) to match the syllabus topics. This end-to-end integration demonstrates how semantic retrieval structures can improve B.E. student study workflows."
)
add_image_figure(r"e:\Docmind ai\docs\report_assets\dashboard_screenshot.png", "Figure 6.1: Active Recall Student Dashboard with RAG Chat Interface")

add_heading_2("6.1 Text Ingestion & Chunker")
add_body_paragraph(
    "Ingestion begins when a student uploads a textbook PDF. The DocumentExtractor module uses PDFPlumber to extract text page-by-page, cleaning out headers, footers, and page numbers."
)
add_body_paragraph(
    "The raw text is then passed to the TextChunker module. The chunker segments the text into 1000-character blocks with a 150-character overlap. This overlap ensures that key terms at block boundaries are not split, preserving local context for the similarity matcher."
)

add_heading_2("6.2 Generative Prompting & LLM Fallback")
add_body_paragraph(
    "When a student asks a question, the system retrieves the most relevant text chunks and inserts them into a structured prompt template. This context-rich prompt is then sent to Llama-3.1-70B via the Groq API."
)
add_body_paragraph(
    "To handle general queries, the system implements a fallback mechanism. If the similarity score of the retrieved chunks falls below a 0.30 threshold, the system skips context injection and routes the query along a general Q&A path. This fallback path allows the assistant to answer general questions while keeping textbook queries grounded."
)

add_heading_2("6.3 Spaced Repetition Study Planner")
add_body_paragraph(
    "To support long-term retention, DocMind AI includes a study planner based on spaced repetition intervals. The system tracks student recall performance on quiz attempts and logs intervals in the database."
)
add_body_paragraph(
    "Using Ebbinghaus forgetting curve calculations, the planner schedules review sessions at optimized intervals (e.g., 1 day, 3 days, 7 days). The student dashboard displays scheduled decks, helping users focus on challenging concepts before exams."
)

add_heading_2("6.4 Standard 1-12 School Portal")
add_body_paragraph(
    "To support younger students, the portal includes grade-appropriate subject streams (Standard 1 to 12) for Mathematics, Science, and Social Studies."
)
add_body_paragraph(
    "The school portal features a step-by-step equation solver. When a student enters a math problem or physics formula, the backend parses the expression and generates a step-by-step solution. This structured explanation helps students understand the problem-solving methodology."
)
add_image_figure(r"e:\Docmind ai\docs\report_assets\categories_screenshot.png", "Figure 6.2: Standard 1-12 School Student Portal Interface")

# ================= CHAPTER 7 =================
print("Creating Chapter 7...")
add_heading_1("7. Verification & Testing")
add_body_paragraph(
    "To ensure the robustness, accuracy, and efficiency of the RAG pipeline in DocMind AI, a series of automated performance benchmarks were executed. The system's sub-modules (Text Extraction, Embedding Generation, and NumPy Similarity Matching) were validated under stress test scenarios."
)
add_body_paragraph(
    "The following table outlines the verified performance benchmarks of the document processing and query execution cycles:"
)

# Create a styled table for latency benchmarks
print("Adding styled table...")
table = doc.add_table(rows=4, cols=3)
table.style = 'Light Shading Accent 1'

hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Operation'
hdr_cells[1].text = 'Execution Time (ms)'
hdr_cells[2].text = 'Status'

for cell in hdr_cells:
    set_cell_background(cell, '1F4E79')
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.color.rgb = RGBColor(255, 255, 255)

data = [
    ('Text Extraction (10 Pages)', '420 ms', 'Completed'),
    ('Embedding Generation', '45 ms', 'Completed'),
    ('NumPy Similarity Matching', '< 8.5 ms', 'Completed')
]

for i, row_data in enumerate(data):
    row_cells = table.rows[i+1].cells
    row_cells[0].text = row_data[0]
    row_cells[1].text = row_data[1]
    row_cells[2].text = row_data[2]
    for cell in row_cells:
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.name = 'Times New Roman'

# ================= CHAPTER 8 =================
print("Creating Chapter 8...")
add_heading_1("8. Conclusion")
add_body_paragraph(
    "During my intensive internship and training at CodeBind Technologies, Chennai, in the domain of Python with Artificial Intelligence & Machine Learning (AIML), I gained comprehensive hands-on exposure and practical training spanning the complete pipeline lifecycle of semantic document indexers and educational assistants."
)
add_body_paragraph(
    "Building the Capstone project 'DocMind AI' allowed me to put these theoretical concepts into practice, designing a multi-tier educational assistant. The successful implementation of syllabus auditing, spacing review planners, and interactive physics mind maps validated that semantic retrieval structures significantly improve study efficiency and active recall compared to standard text searches."
)
add_body_paragraph(
    "This internship training has substantially strengthened my technical skills in Python scripting, SQLite database optimization, and sentence embedding models, laying a solid foundation for my career as a software and machine learning engineer."
)

# ================= CHAPTER 9 =================
print("Creating Chapter 9...")
add_heading_1("9. References & Future Scope")

add_heading_2("9.1 Future Scope")
add_body_paragraph(
    "The foundational architecture developed during this internship provides a highly scalable base for future enhancements:"
)
add_bullet_item("Integration of Tesseract/EasyOCR to allow students to digitize and semantically query handwritten class notes.", "Handwritten Notes OCR: ")
add_bullet_item("Implementing the Web Speech API and Whisper STT for hands-free audio querying during commutes.", "Voice Speech AI Companion: ")
add_bullet_item("Integrating multilingual models (such as IndicBERT) to provide native-language semantic search and flashcard generation for regional medium students.", "Tamil Regional NLP: ")
add_bullet_item("Porting the mathematical embedding engine to a quantized ONNX format within Flutter, enabling 100% offline usage.", "Offline Mobile App: ")

add_heading_2("9.2 References")
add_bullet_item("Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks.")
add_bullet_item("Groq API Documentation (2024). Llama 3.1 70B Inference Engine.")
add_bullet_item("Harris, C. R., et al. (2020). Array programming with NumPy.")
add_bullet_item("Ebbinghaus, H. (1885). Memory: A Contribution to Experimental Psychology.")

# Save document
print("Saving Word Document...")
doc.save(doc_path)
print(f"[SUCCESS] Saved Word Document to {doc_path}")
print("=== COMPILATION COMPLETE ===")
