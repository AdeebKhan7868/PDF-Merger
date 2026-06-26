from PyPDF2 import PdfMerger

def merge(pdfs, output_name="Merged PDF"):

    merger = PdfMerger()

    for pdf in pdfs:
        merger.append(pdf)

    merger.write(output_name)
    merger.close()
    print(f"PDF is merged as {output_name}")

files = [r"C:/Users/mrakh/documents/PDF/2.pdf",
         r"C:/Users/mrakh/documents/PDf/3.pdf"]
merge(files, r"C:/Users/mrakh/documents/PDF/Final.pdf")

