# 📚 End-to-End Math AI Agent

## This project is a **End to End Math AI Agent System** built with **Django**, **LangChain**,  **LangChain Tools**
 
It allows users to ask questions via a web interface HTML, solves complex mathematical problems, retrieves general knowledge from Wikipedia, and searches the web for recent information using intelligent reasoning.


## 🌟 Features
-  **AI-Powered Question Answering:** Solve math problems, reasoning questions, and general knowledge queries.
-  **Wikipedia Integration:** Retrieve factual and historical information.
-  **Mathematical Computation:** Handles step-by-step calculations using LLM-powered math tools.
-  **Web Search:** Search for recent or specific information online using Tavily.
-  **Web Interface:** User-friendly HTML interface via Django templates.
-  **REST API Ready:** Easily extendable if you want to expose AI agent endpoints.
-  **Scalable & Modular:** Add more tools or integrate new LLMs easily.
-  **Smooth UX:** Handles errors gracefully and returns structured answers.


## 🛠️ Tech Stack
- **Backend**: Django (Python web framework for building the AI agent interface)   
- **AI/ML**: LangChain, ChatGroq (Gemma2-9B-IT)
- **Tools Integration:** WikipediaAPIWrapper, LLMMathChain, TavilySearchResults 
- **Frontend**: HTML templates (Django), optionally TailwindCSS for styling 
- **Environment**: Python 3.11.13


## **Setup Guide (Windows Command Prompt)*

### **Step 1:** Clone the Repository
```bash
git clone https://github.com/hannan70/end-to-end-math-ai-agent.git

cd end-to-end-math-ai-agent
```

### **Step 1:** Create Virtual Environment
```bash
conda create -p venv python==3.11.13 (version: Python 3.11.13)
```

### **Step 2:** Activate Environment
```bash
conda activate venv\
```

### **Step 3:** Create .env File
```bash
Create a .env file in the project root and add:

GROQ_API_KEY="******************"
TAVILY_API_KEY="******************"
```

### **Step 4:** Install Packages
```bash
pip install -r requirements.txt
```
 
### **Step 5:** Run FastAPI (for API)
```bash
python manage.py runserver
API will run at: http://127.0.0.1:8000/
```
 
 
## 📄 API Documentation
![Frontend View ](ui-image.png)

## 📝 License

This project is **open-source** and built with ❤️ using **Django**, **LangChain**,  **LangChain Tools**  and modern **NLP techniques**.  
Feel free to use, modify, and distribute under the terms of the MIT License.