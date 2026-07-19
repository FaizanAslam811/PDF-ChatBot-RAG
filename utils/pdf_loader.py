import fitz


class PDFLoader:

    def extract_text(self, pdf_path):

        text = ""

        try:
            document = fitz.open(pdf_path)

            for page in document:
                text += page.get_text()

            document.close()

            return text

        except Exception as e:
            print("Error:", e)
            return ""