from html_preprocessor import HTMLPreprocessor
from fpdf import FPDF
from bs4 import BeautifulSoup
import re

class PDF(FPDF):
    def header(self):
        self.rect(5, 5, 200, 287)

pp = HTMLPreprocessor(url="https://www.anthropic.com/research/building-ai-cyber-defenders")
cc = pp.clean()
soup = BeautifulSoup(cc, "html.parser")
para = soup.find_all("p")

joint = " ".join(i.get_text(" ", strip=True) for i in para)
joint = re.sub(r"\s+", " ", joint)
joint = joint.replace("’", "'")
joint = joint.replace("“", '"')
joint = joint.replace("”", '"')
joint = joint.replace("–", "-")
joint = joint.replace("—", "-")
joint = joint.replace("…", "...")
joint = joint.encode("latin-1", "replace").decode("latin-1")

pdf = PDF()
pdf.add_page()
pdf.set_font("Helvetica", size=24, style="B")
pdf.cell(0, 10, "Building AI For Cyber Defenders", ln=True, align="C")

pdf.ln(5)
pdf.set_font("Arial", size=12)
pdf.multi_cell(0, 10, joint)

pdf.output("article.pdf")
print("Successful")
