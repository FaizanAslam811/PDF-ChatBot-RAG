from langchain_community.vectorstores import FAISS
from utils.embeddings import EmbeddingModel

import os



class VectorDatabase:


    VECTOR_PATH = "vectorstore"



    def __init__(self):

        self.embedding = (
            EmbeddingModel()
            .get_embeddings()
        )



    # ---------------- Create Vector Store ---------------- #

    def create_vectorstore(
        self,
        chunks
    ):


        db = FAISS.from_texts(
            texts=chunks,
            embedding=self.embedding
        )


        db.save_local(
            self.VECTOR_PATH
        )


        return db




    # ---------------- Load Vector Store ---------------- #

    def load_vectorstore(
        self
    ):


        if not os.path.exists(
            self.VECTOR_PATH
        ):

            return None



        try:

            db = FAISS.load_local(
                self.VECTOR_PATH,
                self.embedding,
                allow_dangerous_deserialization=True
            )


            return db


        except Exception:

            return None