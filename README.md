\# Agentic AI Inventory Management Assistant



An Agentic AI-based inventory assistant that uses the Model Context Protocol (MCP) to retrieve inventory information and weekly sales through natural-language queries.



\## Project Overview



This project demonstrates how an AI assistant can interact with external tools to retrieve structured business data. It combines an MCP server with a locally running Large Language Model (LLM) to answer inventory-related questions.



\## Key Features



\- \*\*Inventory Tracking:\*\* Retrieves current inventory levels using MCP tools.

\- \*\*Sales Analysis:\*\* Fetches weekly sales information.

\- \*\*Natural Language Interaction:\*\* Allows users to ask inventory-related questions in plain English.

\- \*\*Tool Integration:\*\* Uses MCP for communication between the AI client and server.

\- \*\*Local LLM:\*\* Integrates Qwen 2.5 through Ollama.



\## Technologies Used



\- Python

\- Model Context Protocol (MCP)

\- Ollama

\- Qwen 2.5 (3B)

\- Large Language Models (LLMs)

\- Tool Calling



\## Project Structure



```text

agentic-ai-inventory-assistant/

│

├── server.py

├── local\_client.py

├── requirements.txt

├── README.md

└── .gitignore

```



\## How It Works



1\. The MCP server exposes inventory and weekly sales tools.

2\. The client connects to the MCP server.

3\. The user submits a question in natural language.

4\. The LLM identifies the relevant tool and requests its execution.

5\. The MCP server executes the requested tool and returns the data.

6\. The client uses the returned information to generate a response.



\## Setup and Installation



\### 1. Clone the repository



```bash

git clone https://github.com/Bhavana-003/agentic-ai-inventory-assistant.git

cd agentic-ai-inventory-assistant

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



Activate it on Windows:



```powershell

.venv\\Scripts\\activate

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Install Ollama and download the model



Install Ollama from https://ollama.com/



Then run:



```bash

ollama pull qwen2.5:3b

```



Make sure the Ollama service is running.



\### 5. Run the application



```bash

python local\_client.py

```



\## Learning Outcomes



\- Understanding Agentic AI architecture.

\- Working with Model Context Protocol (MCP).

\- Integrating local LLMs using Ollama.

\- Connecting AI models with external tools.

\- Building a Python-based AI application.



\## Future Improvements



\- Integrate a real inventory database.

\- Add stock-level alerts and restocking suggestions.

\- Develop a web-based user interface.

\- Improve response validation and error handling.



\## Author



\*\*Bhavana Nagandla\*\*



\- GitHub: https://github.com/Bhavana-003

\- Project: https://github.com/Bhavana-003/agentic-ai-inventory-assistant

