from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "EXECUTIVE_SALES_PERFORMANCE_REPORT.md"
OUTPUT = ROOT / "docs" / "EXECUTIVE_SALES_PERFORMANCE_REPORT.docx"
lines = SOURCE.read_text(encoding="utf-8").splitlines()
doc = Document()
sec = doc.sections[0]
sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.82); sec.right_margin=Inches(.82)
for name,size,color in [("Title",28,"17365D"),("Heading 1",18,"17365D"),("Heading 2",13,"2F75B5"),("Heading 3",11,"168C8C")]:
    st=doc.styles[name]; st.font.name="Aptos Display"; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color)
doc.styles["Normal"].font.name="Aptos"; doc.styles["Normal"].font.size=Pt(10)
header=sec.header.paragraphs[0]; header.text="EXECUTIVE SALES PERFORMANCE DASHBOARD  |  PROJECT REPORT"
header.runs[0].font.size=Pt(8); header.runs[0].font.bold=True
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
footer.add_run("Power BI • Adventure Works sales analytics  |  ")
field=OxmlElement("w:fldSimple"); field.set(qn("w:instr"),"PAGE"); footer._p.append(field)

def add_table(block):
    rows=[[c.strip() for c in ln.strip().strip("|").split("|")] for ln in block]
    if len(rows)>1 and all(re.fullmatch(r":?-{3,}:?",c.replace(" ","")) for c in rows[1]): rows.pop(1)
    t=doc.add_table(rows=0,cols=len(rows[0])); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        for j,value in enumerate(row):
            cells[j].text=value; cells[j].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for run in cells[j].paragraphs[0].runs: run.font.size=Pt(8.5)
            if ri==0:
                sh=OxmlElement("w:shd"); sh.set(qn("w:fill"),"17365D"); cells[j]._tc.get_or_add_tcPr().append(sh)
                for run in cells[j].paragraphs[0].runs: run.font.bold=True; run.font.color.rgb=RGBColor(255,255,255)
            elif ri%2==0:
                sh=OxmlElement("w:shd"); sh.set(qn("w:fill"),"F1F5F9"); cells[j]._tc.get_or_add_tcPr().append(sh)
    doc.add_paragraph()

# Cover page
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(100)
r=p.add_run("EXECUTIVE SALES\nPERFORMANCE DASHBOARD"); r.bold=True; r.font.name="Aptos Display"; r.font.size=Pt(29); r.font.color.rgb=RGBColor.from_string("17365D")
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run("Project Report | Microsoft Power BI"); r.font.size=Pt(16); r.font.color.rgb=RGBColor.from_string("2F75B5")
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run("Adventure Works • Sales, product, customer and territory analytics")
doc.add_page_break()

doc.add_heading("Table of Contents",0)
p=doc.add_paragraph(); f=OxmlElement("w:fldSimple"); f.set(qn("w:instr"),'TOC \\o "1-3" \\h \\z \\u'); p._p.append(f)
doc.add_paragraph("If the table of contents is not populated automatically, right-click it in Word and select Update Field → Update entire table.")
doc.add_page_break()

i=0; first_title=True
while i<len(lines):
    line=lines[i].strip()
    if not line: i+=1; continue
    if line.startswith("|"):
        block=[]
        while i<len(lines) and lines[i].strip().startswith("|"):
            block.append(lines[i].strip()); i+=1
        add_table(block); continue
    if line.startswith("# "):
        if first_title: doc.add_heading(line[2:],0); first_title=False
        else: doc.add_heading(line[2:],1)
    elif line.startswith("## "): doc.add_heading(line[3:],1)
    elif line.startswith("### "): doc.add_heading(line[4:],2)
    elif line.startswith(">"):
        p=doc.add_paragraph(line[1:].strip()); 
        for r in p.runs: r.italic=True; r.font.color.rgb=RGBColor.from_string("5B6573")
    elif line.startswith("- "): doc.add_paragraph(line[2:],style="List Bullet")
    elif re.match(r"^\d+\. ",line): doc.add_paragraph(re.sub(r"^\d+\. ","",line),style="List Number")
    else: doc.add_paragraph(line)
    i+=1
doc.core_properties.title="Executive Sales Performance Dashboard — Project Report"
doc.core_properties.subject="Adventure Works sales analytics using Microsoft Power BI"
doc.save(OUTPUT)
print("Generated", OUTPUT)
