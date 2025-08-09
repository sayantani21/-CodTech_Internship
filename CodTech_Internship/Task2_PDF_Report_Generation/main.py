import pandas as pd
from fpdf import FPDF

df = pd.read_csv("sample_data.csv")

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Sample Report", ln=True, align="C")
pdf.ln(10)
for index, row in df.iterrows():
    pdf.cell(200, 10, txt=f"{row['Name']} scored {row['Score']}", ln=True)
pdf.output("report.pdf")

