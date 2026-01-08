import pandas as pd
import pdfplumber

def read_excel(file_path):
    return pd.read_excel(file_path)

def read_pdf(file_path):
    rows = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                headers = table[0]
                for row in table[1:]:
                    rows.append(dict(zip(headers, row)))
    return pd.DataFrame(rows)
