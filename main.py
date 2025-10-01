from collections import defaultdict
import io
import os
import re
import time

import requests
from bs4 import BeautifulSoup
from PyPDF2 import PdfFileMerger

def maybe_cached(cache_file: str) -> str | None:
    try:
        with open(cache_file, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None

def parse_url(url: str, cached: str | None = None) -> BeautifulSoup:
    if cached is None:
        response = requests.get(url, verify=False)
        time.sleep(REQUEST_BREAK)  # Be polite and avoid overwhelming the server
        content = response.content.decode("utf-8", "ignore")
    else:
        content = cached

    return BeautifulSoup(content, "html.parser")

REQUEST_BREAK = 5.5

operator_data = defaultdict(list)
for page in [0, 200]:
    url = f"https://www.ancom.ro/resurse-de-numerotatie_218/Pagina/{page}"
    soup = parse_url(url, maybe_cached(f"cache/page{page}.html"))

    table = soup.find(lambda tag: tag.name == "table" and "insiruire" in tag.get("class", []))
    rows = table.find_all("tr")[1:] # skip header row

    for row in rows:
        cols = row.find_all("td")

        operator_name = cols[1].text.strip()
        document_link = cols[-1].find("a")["href"]

        operator_data[operator_name].append(document_link)

for operator, links in operator_data.items():
    if os.path.exists(f"{operator}-ALOCARI.pdf"):
        print(f"Skipping {operator}, PDF already exists.")
        continue
    print(f"Processing operator: {operator} with {len(links)} documents")
    pdf_merger = PdfFileMerger()

    for link in links:
        print('link', link)

        pdf_url_file_name = f"{operator}-PDFPATH-{link.split('/')[-1]}.txt"
        if os.path.exists(pdf_url_file_name):
            with open(pdf_url_file_name, "r") as f:
                pdf_link = f.read().strip()
        else:
            soup = parse_url(link)
            pdf_link = soup.find(lambda tag: tag.name == "a" and re.match(r"^https?://www\.ancom\.ro/uploads/forms_files/.*\.pdf$", tag["href"]))["href"]
            with open(pdf_url_file_name, "w") as f:
                f.write(pdf_link)

        print('pdf_link', pdf_link)

        pdf_file_name = f"{operator}-PARTIAL-{pdf_link.split('/')[-1]}"
        if os.path.exists(pdf_file_name):
            print(f"Using cached PDF: {pdf_file_name}")
            pdf_merger.append(pdf_file_name)
        else:
            response = requests.get(pdf_link, verify=False)
            time.sleep(REQUEST_BREAK)  # Be polite and avoid overwhelming the server
            pdf_merger.append(io.BytesIO(response.content))
            with open(pdf_file_name, "wb") as f:
                f.write(response.content)

    pdf_merger.write(f"{operator}-ALOCARI.pdf")
    pdf_merger.close()
