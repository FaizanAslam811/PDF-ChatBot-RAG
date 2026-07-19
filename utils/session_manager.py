import streamlit as st
import json
import os
from datetime import datetime



class SessionManager:


    HISTORY_FOLDER = "data/history"



    # ---------------- Initialize ---------------- #

    @staticmethod
    def initialize():


        if not os.path.exists(
            SessionManager.HISTORY_FOLDER
        ):

            os.makedirs(
                SessionManager.HISTORY_FOLDER
            )



        if "messages" not in st.session_state:

            st.session_state.messages = []



        if "chat_name" not in st.session_state:

            st.session_state.chat_name = None




    # ---------------- Add Message ---------------- #

    @staticmethod
    def add(
        role,
        content
    ):


        st.session_state.messages.append(

            {

                "role": role,

                "content": content,

                "time":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

            }

        )




    # ---------------- Get History ---------------- #

    @staticmethod
    def get_history():


        return st.session_state.messages




    # ---------------- Clear Chat ---------------- #

    @staticmethod
    def clear():


        st.session_state.messages = []

        st.session_state.chat_name = None




    # ---------------- Save Chat ---------------- #

    @staticmethod
    def save_chat():


        filename = (

            datetime.now()
            .strftime("%Y%m%d_%H%M%S")

            + ".json"

        )


        path = os.path.join(

            SessionManager.HISTORY_FOLDER,

            filename

        )



        with open(

            path,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                st.session_state.messages,

                file,

                indent=4,

                ensure_ascii=False

            )



        return path




    # ---------------- Load Chat ---------------- #

    @staticmethod
    def load_chat(
        path
    ):


        try:


            if os.path.exists(path):


                with open(

                    path,

                    "r",

                    encoding="utf-8"

                ) as file:


                    st.session_state.messages = json.load(file)



                return True



        except Exception as e:


            print(
                "Chat loading error:",
                e
            )



        return False