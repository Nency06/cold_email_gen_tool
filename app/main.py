import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from chains import Chain
from demo import Demo
from utils import clean_text

def create_streamlit_app(llm, demo, clean_text):
    st.title("Cold Mail Generatore")
    url_input = st.text_input("Enter a URL:", value="https://jobs.sap.com/go/Germany/8806101/")
    submit_button = st.button("Submit")

    if submit_button:
        try:
            loader = WebBaseLoader([url_input])
            data = clean_text(loader.load().pop().page_content)
            demo.load_demo()
            jobs = llm.extract_jobs(data)
            for job in jobs:
                skills = job.get('skills', [])
                links = demo.query_links(skills)
                email = llm.write_mail(job, links)
                st.code(email, language="markdown")
        except Exception as e:
            st.error(f"An Error: {e}")

if __name__ == "__main__":
    chain = Chain()
    demo = Demo()
    st.set_page_config(layout="wide", page_title="Cold Email Generatore", page_icon="@")
    create_streamlit_app(chain, demo, clean_text)


    
    
