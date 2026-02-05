

# 🤖 AI Operations Assistant

An AI-powered operations assistant built using **Streamlit**, **LangChain**, and **Google Gemini**.  
The system understands natural language queries, plans the required steps using an AI agent, executes external tools, and returns verified results to the user.

---

## 🛠️ Setup Instructions (Run Locally on Localhost)

### Step 1: Clone the Repository


git clone <repository-url>
cd GenAI_Assignment

## Step 2: Create and Activate Virtual Environment
python -m venv myenv
myenv\Scripts\activate   # Windows


## Step 3: Install Required Dependencies
pip install -r requirements.txt


## Step 4: Run the Application
streamlit run main.py

http://localhost:8501


## Environment Variables Required
GOOGLE_API_KEY=AIzaSyAEFGZVtjTghKnRLrTYonrJjN1xnjlpCvI
OPENWEATHER_API_KEY=8dabaf51257502cf8e40d899070f7955
GITHUB_TOKEN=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

## Architecture Explanation (Agents + Tools)
User
 ↓
Streamlit UI
 ↓
Planner Agent (Gemini LLM)
 ↓
Tool Execution Layer
 ↓
Verifier (Gemini LLM)
 ↓
Final Response


## Example Prompts to Test the System

Find top 3 Python machine learning repositories

Show popular AI GitHub projects

What is the weather in Mumbai?

Check weather in New York

Find trending LangChain repositories