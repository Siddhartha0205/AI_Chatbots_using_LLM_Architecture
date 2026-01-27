# Gen AI Project - Cold Email Generator using Llama 3

<h2>Mission</h2>
To develop a cold email generator using LLM architecture


<h2>Problem Statement</h2>
Look at the scenario, where a product based company is looking for a candidate with a specific skillset. They posted a hiring announcment with necessary information. The sales team of a software services company (TCS, Infosys, AtliQ) approaches these product based companies writing a cold email. 

But how do the sales team from software services company hold the knowledge or achievements in technical domain ? This problem is addressed in this project and is solved by developing a LLM application. 

This application helps the Business Development Executive (BDE) by generating a cold email which is relevant to the job posting by highlighting the projects and achievements of their software service company. Thus by further tweaking, the sales team can contact their clients without requiring any technical background.


<h2>Stakeholder Analysis</h2>
<ul>
  <li>Product based company - The entity looking to recruit a candidate with certain skillset (Here Nike)</li>

  <li>Software services company - The entity interested in writing cold email using this LLM architecture and build a connection with candidate seeker (Here AtliQ)</li>
</ul>


<h2>Design and Architecture</h2>

<ul>
  <li>Firstly, the text related to the job description is extracted from the career webpage using LangChain framework. </li>

  <li>This extracted text is parsed into JSON format that gives a dictionary representation</li>

  <li>This JSON data is now sent to ChromDB (vector database). This database already holds the data of the portfolio URLs of the project and achievements of the software service company (here AtliQ). </li>

  <li>Finally, this entire set of data is sent to LLM architecture (here Llama 3) which ultimately generates a cold email with relevant information highlighted.</li>
</ul>

**Technical Architecture picture**

In this project, <a href = "https://console.groq.com/home"> GroqCloud </a> is used to run the Llama 3 model in cloud as it provides users with very high inference speed. Traditionally, Ollama is used to pull and run the Llama models locally. However, it comes with slow inference issues.

Create a LangChain pipeline using LLM called from groqcloud platform with a prompt to extract job description from the career website

<--web format page extraction-->

Parse the scraped information from the webpage from text format to JSON format

A vector Database collection using ChromaDB is created which contains skills and the URLs of their respective portfolio

Now, create a pipeline chain to LLM with prompt instructions to create a cold email while providing the job description and portfolio database and invoke this chain


<h2>Results</h2>

This project is simulated using Streamlit framework

Streamlit is an open source framework that helps software developers and data scientists to execute and test their code by designing a very quick and minimum viable UI.

This UI accepts a URL for the job description and a button to submit. When the button is clicked, the LLM pipeline is invoked and the result i.e., the cold email, is generated as output.

Upon running the streamlit framework:

It pops up the screen with a text box and submit button giving a basic UI to test the prototype

As soon as the submit button is clicked, the LLM is invoked to scrap the webpage, extract the content, change it to JSON format and generate the email by adding the portfolio URLs saved in the vector database with respect to skills mentioned in the webpage


Here is the screen recording of entire simulation:


<h2>References</h2>

<ul>
  <li>https://youtu.be/CO4E_9V6li0?si=NWZBi-ZEvQSnCtME</li>
</ul>

