import streamlit as st
from Utils import extract_pdf,create_vector_store
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

st.set_page_config(page_title="Resume Analyzer")
st.title("Resume Analyzer AI")

jd_text = st.text_area("Paste the job description ")


resume_file = st.file_uploader("Upload your resume (PDF format)", type=["pdf"])
job_description = st.text_area("Paste the job description here")
if st.button("Analyze Resume"):
    if resume_file and jd_text:
        #Extract Resume
        resume_text = extract_pdf(resume_file)
        #combine resume plus job description 
        combine_text = resume_text + "\n\n" + jd_text

        #Create vector store
        vector_store = create_vector_store(combine_text)
        retriver = vector_store.as_retriever()

        llm = Ollama(model ="gemma2:latest")

        #prompt template design
        prompt = ChatPromptTemplate.from_template("""
        You are an placement trainer AI . You will be given a job description and a resume. Your task is to analyze the resume against the job description and provide feedback on how well the candidate matches the requirements of the job.

        context:
        {context}

        Question:
        {question}

        provide:
        1. Skill gap analysis
        2. missing technologies
        3. ATS score (0-100)
        4. 10 technical interview questions based on the job description
        5. Resume improvement suggestions
        6. Skills suggestions for the candidate to learn to improve their chances of getting the job
        7. Provide a summary of the resume and job description match
        """ )

        chain = (
            {
            "context": retriver,
            "question": RunnablePassthrough()
            }
            | prompt
            | llm
            | StrOutputParser


        )

        reponse = chain.invoke("Analyze resume against job description")

        st.subheader("Analysis result")
        st.write("Response")
    else: 
        st.warning("Please upload resume and job description")

        



