import os
import json
import hashlib
from datetime import datetime


class DocumentManager:


    DATA_FILE = "data/metadata.json"
    UPLOAD_FOLDER = "data/uploads"



    # ---------------- Initialize ---------------- #

    @staticmethod
    def initialize():

        if not os.path.exists("data"):
            os.makedirs("data")


        if not os.path.exists(
            DocumentManager.UPLOAD_FOLDER
        ):
            os.makedirs(
                DocumentManager.UPLOAD_FOLDER
            )


        if not os.path.exists(
            DocumentManager.DATA_FILE
        ):

            with open(
                DocumentManager.DATA_FILE,
                "w"
            ) as file:

                json.dump(
                    [],
                    file
                )



    # ---------------- File Hash ---------------- #

    @staticmethod
    def get_file_hash(file):

        hash_object = hashlib.md5()


        for chunk in iter(
            lambda: file.read(4096),
            b""
        ):

            hash_object.update(
                chunk
            )


        file.seek(0)


        return hash_object.hexdigest()



    # ---------------- Check Existing PDF ---------------- #

    @staticmethod
    def is_processed(file_hash):


        with open(
            DocumentManager.DATA_FILE,
            "r"
        ) as file:

            documents = json.load(file)



        for doc in documents:

            if doc["hash"] == file_hash:

                return True



        return False




    # ---------------- Save PDF ---------------- #

    @staticmethod
    def save_document(
        uploaded_file,
        file_hash
    ):


        path = os.path.join(
            DocumentManager.UPLOAD_FOLDER,
            uploaded_file.name
        )



        with open(
            path,
            "wb"
        ) as file:

            file.write(
                uploaded_file.getbuffer()
            )



        return path




    # ---------------- Mark Processed ---------------- #

    @staticmethod
    def mark_processed(
        file_hash,
        file_name,
        chunks
    ):


        with open(
            DocumentManager.DATA_FILE,
            "r"
        ) as file:

            documents = json.load(file)



        documents.append(
            {

                "name": file_name,

                "hash": file_hash,

                "chunks": chunks,

                "date":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

            }
        )



        with open(
            DocumentManager.DATA_FILE,
            "w"
        ) as file:

            json.dump(
                documents,
                file,
                indent=4
            )