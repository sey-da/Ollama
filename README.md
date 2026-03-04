# Local LLM Chat Interface with Ollama and Streamlit

## Project Overview
This project implements a simple local chatbot interface using a Large Language Model (LLM) running on a local machine. The application uses Ollama to run the language model locally and Streamlit to build an interactive graphical user interface (GUI). The system allows the user to ask questions and receive responses from the model in real time.

The purpose of this project is to demonstrate how a local LLM can be integrated into a Python application and accessed through a simple web interface.

## Technologies Used
Python  
Ollama  
Streamlit  
Gemma 2B Model  

## Project Setup

### 1. Install Ollama
First, Ollama was installed to run the language model locally.  
Then the model was downloaded with the following command:

ollama pull gemma:2b

### 2. Create Project Directory
A new project folder was created:

mkdir ollama_project  
cd ollama_project

### 3. Create a Virtual Environment
A virtual environment was created to manage project dependencies:

python3 -m venv venv  
source venv/bin/activate

### 4. Install Required Libraries
The required Python libraries were installed:

pip install streamlit ollama

### 5. Build the Streamlit Application
A Python file called app.py was created.  
The application performs the following steps:

- Accepts user input through the Streamlit interface
- Sends the user message to the local LLM using the Ollama API
- Receives the response from the model
- Displays the response in the web interface
- Stores conversation history during the session

### 6. Run the Application
The application can be started using the following command:

streamlit run app.py

After running the command, the application will open in a browser at:

http://localhost:8501

## Features
Local LLM inference  
Interactive chatbot interface  
Conversation history  
Runs completely on a local machine  
No external API required  

## Model
This project uses the Gemma 2B model running locally with Ollama.

## Conclusion
This project demonstrates how local language models can be integrated with Python applications and deployed through a lightweight web interface using Streamlit. Running models locally enables experimentation with AI systems without relying on external APIs or cloud services.
