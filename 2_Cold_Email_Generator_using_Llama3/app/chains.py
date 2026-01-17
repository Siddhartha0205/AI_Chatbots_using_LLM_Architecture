import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()

os.getenv("GROQ_API_KEY")


class Chain:
    def __init__(self):
        self.llm = ChatGroq(temperature = 0, groq_api_key = "",model_name = "llama-3.3-70b-versatile")   #add yourt own API key

    def extract_jobs(self, cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}

            ### INSTRUCTION:
            Your job is to extract the job postings and return them in JOSN format containing the following keys: 'role', 'experience', 'skills', and 'description'.
            Only return the valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )

        chain_extract = prompt_extract | self.llm

        res = chain_extract.invoke(input = {'page_data': cleaned_text})

        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)
        
        except OutputParserException:
            raise OutputParserException("Context too big. Unable to parse jobs.")
        
        return res if isinstance(res, list) else [res]
    
    def write_email(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### INSTRUCTION:
            You are Mohan, a business development executive at AtliQ. AtliQ is an AI & Software consulting company that provides the seamless integration fo business process through automated tools.
            Over our experience, we have empowered numerous enterprises with tailored solutions, forecasting scalability in process optimization, cost reduction, and heightened overall efficiency.
            Your job is to write a cold email to the client regarding the job mentioned above describing the capabilities in fulfilling their needs.
            Also add the most relevant ones from the following links to showcase AtliQ's portfolio: {portfolio_links}
            Remember that you are Mohan, BDE from AtliQ.
            Do not provide a preamble.
            ###EMAIL (NO PREAMBLE):
            """
        )

        chain_email = prompt_email | self.llm

        res = chain_email.invoke({
            'job_description': str(job),
            'portfolio_links': links
        })

        return res.content

if __name__ =="__main__":
    print(os.getenv("GROQ_API_KEY"))