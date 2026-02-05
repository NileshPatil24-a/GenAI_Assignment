# File: llm/provider.py
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"

def get_llm():
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if MOCK_MODE:
        # Return mock LLM for testing without API quota
        class MockLLM:
            def invoke(self, prompt):
                class MockResponse:
                    content = "Mock response - API quota exhausted. Use mock mode for testing."
                return MockResponse()
            
            def with_structured_output(self, schema):
                class MockAgent:
                    def invoke(self, prompt):
                        from agents.planner import Plan, TaskStep
                        # Return mock plan based on keyword detection
                        if "weather" in prompt.lower():
                            return Plan(steps=[TaskStep(tool="weather", query="London")])
                        else:
                            return Plan(steps=[TaskStep(tool="github", query="python")])
                return MockAgent()
        return MockLLM()
    
    # Try gemini-2.0-flash which should be available
    return ChatGoogleGenerativeAI(
        model="Gemini 2.5 Flash Native Audio Dialog", 
        temperature=0, 
        google_api_key=api_key
    )



