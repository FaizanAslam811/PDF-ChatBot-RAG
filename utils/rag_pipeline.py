from utils.pdf_loader import PDFLoader
from utils.splitter import TextSplitter
from utils.vector_db import VectorDatabase

from models.summarizer import Summarizer
from models.answer_generator import AnswerGenerator



class RAGPipeline:


    def __init__(self):

        self.loader = PDFLoader()

        self.splitter = TextSplitter()

        self.vector_db = VectorDatabase()

        self.summarizer = Summarizer()

        self.answer_generator = AnswerGenerator()



    # ---------------- Process PDF ---------------- #

    def process_pdf(
        self,
        pdf_path
    ):


        # Extract text

        text = self.loader.extract_text(
            pdf_path
        )


        if not text:

            raise Exception(
                "No text found in PDF"
            )



        # Split text into chunks

        chunks = self.splitter.split_text(
            text
        )


        if len(chunks) == 0:

            raise Exception(
                "No chunks generated"
            )



        # Create embeddings + vector DB

        self.vector_db.create_vectorstore(
            chunks
        )



        return len(chunks)



    # ---------------- Ask Question ---------------- #

    def ask(
        self,
        question,
        k=3
    ):


        db = self.vector_db.load_vectorstore()



        if db is None:

            return {

                "answer":
                "Please upload and process a PDF first.",

                "summary":"",
                "context":""

            }



        # Retrieve relevant chunks

        docs = db.similarity_search(
            question,
            k=k
        )



        if not docs:

            return {

                "answer":
                "I could not find relevant information in the PDF.",

                "summary":"",
                "context":""

            }



        context = "\n\n".join(
            [
                doc.page_content
                for doc in docs
            ]
        )



        # Generate summary

        summary = self.summarizer.summarize(
            context
        )



        # Generate final answer

        answer = self.answer_generator.answer(
            summary,
            question
        )



        return {

            "answer": answer,

            "summary": summary,

            "context": context

        }