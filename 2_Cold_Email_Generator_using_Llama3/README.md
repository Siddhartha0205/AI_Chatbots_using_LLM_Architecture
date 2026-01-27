# Gen AI Project - Cold Email Generator using Llama 3

<h2>Mission</h2>
To design and develop an LLM-powered cold email generation system that enables software services companies to produce highly personalized, context-aware outreach emails tailored to specific job postings — without requiring deep technical expertise from sales teams.


<h2>Problem Statement</h2>

Product-based companies frequently publish detailed job postings describing the exact technical skill sets and domain expertise they seek. Software services companies aim to engage these organizations through cold email outreach, offering their technical capabilities and project experience.

However, Business Development Executives (BDEs) and sales teams often lack deep technical knowledge, making it challenging to:

<ul> 
  
  <li> Interpret complex technical job descriptions </li>
  
  <li> Align company capabilities with job requirements </li>
  
  <li> Craft compelling, technically relevant cold emails </li>

</ul>

This disconnect can significantly reduce engagement quality and conversion rates.

This project addresses the above challenge by developing a Large Language Model (LLM)-based application that:

<ul>
  
  <li> Analyzes job postings to extract key technical requirements </li>
  
  <li> Matches these requirements with the company’s project portfolio and achievements </li>
  
  <li> Automatically generates high-quality, contextually relevant cold emails </li>

</ul>

This system empowers non-technical sales professionals to produce technically accurate, persuasive outreach, improving efficiency, personalization, and business impact.


<h2>Stakeholder Analysis</h2>
<ul>
  <li> <b> Product based company (here Nike) </b> - Organizations seeking candidates with specific technical skill sets and domain expertise. </li>

  <li> <b> Software services company (here AtliQ) </b>- Firms aiming to proactively engage potential clients by sending technically aligned cold emails, leveraging LLM-driven automation to enhance their outreach strategy. </li>
</ul>


<h2>Design and Architecture</h2>

<ul>
  <li>Job description is programmatically extracted from career webpage using the LangChain framework, enabling automated ingestion of unstructured hiring data. </li>

  <li>The extracted content is transformed into a structured JSON representation, allowing for efficient downstream processing, semantic interpretation, and prompt construction.</li>

  <li>The parsed job data is embedded and queried against ChromaDB, a vector database containing embeddings of project portfolios, technical achievements, and case studies from the software services company (AtliQ). </li>

  <li>The retrieved contextual information, along with the job description, is fed into a Large Language Model (Llama 3) to generate highly personalized, technically aligned cold emails, highlighting the most relevant projects and competencies.</li>
</ul>

<p align="center">
  <img src="Pictures/Architecture.png" width="500"/>
</p>


<h2>Project Workflow</h2>

In this project, <a href = "https://console.groq.com/home"> GroqCloud </a> is utilized to run the Llama 3 model in the cloud, enabling ultra-low-latency inference and high-throughput performance. GroqCloud provides a highly optimized hardware–software stack specifically designed for LLM workloads, significantly outperforming traditional CPU/GPU-based inference pipelines in terms of response time and scalability.

Traditionally, Ollama is used to locally pull and run Llama models. While suitable for experimentation and development, local deployments often suffer from high latency and limited scalability, particularly for real-time applications. By offloading inference to GroqCloud, this system achieves substantially faster response times, making it suitable for production-grade, real-time email generation workflows.

The application automatically extracts job descriptions from the given career webpage, enabling seamless ingestion of real-world hiring data. This extraction pipeline ensures robust handling of unstructured web content and prepares it for downstream LLM processing. 

Here is the workflow:

<ol>

<li> A LangChain-based pipeline is implemented to scrape and extract job descriptions directly from career webpages. </li>

<p float="left">
  <img src="Pictures/webpage_extract.png" width="500" />
</p>

<li> The extracted raw HTML content is processed and passed to a GroqCloud-hosted Llama 3 model, which is prompted to identify and isolate only the relevant job description text. </li>

<p float="left">
  <img src="Pictures/JSON_format_page_extraction.png" width="500" />
</p>

<li> The extracted job description is transformed from unstructured natural language into structured JSON format using an LLM-powered parsing pipeline. </li>

<p float="left">
  <img src="Pictures/JSON_parsed_page_extraction.png" width="500" />
</p>

<li> A vector database collection is created using ChromaDB, which stores <i>Technical skills</i> and <i>Company's portfolio</i>. Each entry is embedded and indexed to enable semantic similarity-based retrieval. </li>

<li> A LangChain-based generation pipeline is constructed, where the structured job description (JSON) and relevant portfolio entries retrieved from ChromaDB are jointly provided to the GroqCloud-hosted Llama 3 model via carefully engineered prompts. </li>

<p float="left">
  <img src="Pictures/prompt_cold_email.png" width="500" />
</p>

</ol>


<h2>Results</h2>

<h3>Streamlit Application</h3>

This project is simulated and deployed as an interactive prototype using the Streamlit framework, enabling rapid testing, demonstration, and validation of the complete LLM pipeline.

Streamlit is an open-source Python framework that allows developers and data scientists to build lightweight, interactive web applications with minimal overhead, making it ideal for rapid prototyping and proof-of-concept development.

<h3>User Interface Design</h3>

A minimal and intuitive user interface (UI) is designed to validate the system’s functionality and usability:

**Input**:
A text box for entering the career webpage URL containing the job description.

**Action**:
A Submit button to trigger the complete LLM-driven pipeline.

**Output**:
A dynamically generated cold email, personalized to the job posting and enriched with relevant portfolio references.

<p float="left">
  <img src="Pictures/streamlit_simulation.png" width="500" />
</p>

<h3>End-to-End execution:</h3>

Upon submitting the job description URL:

<ul>
  <li>The system scrapes the webpage and extracts the job description content.</li>

  <li>The extracted text is parsed and structured into JSON format.</li>

  <li>The structured data is used to query ChromaDB to retrieve relevant portfolio URLs and project information.</li>

  <li>The aggregated context is passed to the GroqCloud-hosted Llama 3 model, which generates a high-quality, context-aware cold email.</li>
</ul>

This fully automated workflow demonstrates the seamless orchestration of web scraping, data processing, semantic retrieval, and LLM-based generation within a single interactive application.

<p float="left">
  <img src="Pictures/streamlit_simulation_output.png" width="500" />
</p>



<h3>Prototype Demonstration</h3>

When the Streamlit application is launched, it renders a clean and responsive UI with a text input field and submission control, enabling easy testing and rapid iteration.

The entire simulation — from URL ingestion to cold email generation — is executed in real time, effectively showcasing the system’s production-readiness and practical applicability.

https://github.com/user-attachments/assets/ccc48088-be33-4a56-be68-176271fc4d91


<h2>Key skills involved in this project</h2>

<ul>
  <li>Designed a full-stack AI prototype integrating LLMs, vector databases, and web scraping</li>

  <li>Built a production-style interactive application for real-time inference</li>

  <li>Demonstrated expertise in rapid prototyping, system integration, and deployment workflows</li>
</ul>


<h2>References</h2>

<ul>
  <li>https://youtu.be/CO4E_9V6li0?si=NWZBi-ZEvQSnCtME</li>
</ul>

