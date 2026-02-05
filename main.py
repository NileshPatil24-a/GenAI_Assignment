import streamlit as st
from agents.planner import Planner
from tools.github_tool import search_github
from tools.weather_tool import get_weather
from llm.provider import get_llm

st.set_page_config(page_title="TrulyMadly AI Ops", layout="wide")
st.title("🤖 AI Operations Assistant")

# Choice for user
task_choice = st.radio(
    "What would you like to do?",
    ["Find Repositories", "Check Weather"],
    horizontal=True
)

placeholders = {
    "Find Repositories": "e.g., Find top 3 Python machine learning repos",
    "Check Weather": "e.g., What is the weather in Mumbai?"
}

query = st.text_input("Enter your request:", placeholder=placeholders[task_choice])

if st.button("Execute Task"):
    if not query.strip():
        st.warning("Please enter a task first.")
    else:
        # We use st.empty() or a simple spinner to keep the UI clean
        with st.spinner("Processing your request..."):
            try:
                # Phase 1: Planning
                planner = Planner()
                plan = planner.generate_plan(query)

                # Phase 2: Execution
                results = []
                for step in plan.steps:
                    if step.tool == "github":
                        res = search_github(step.query)
                    elif step.tool == "weather":
                        res = get_weather(step.query)
                    else:
                        res = "Tool Error"
                    results.append(res)

                # Phase 3: Verification
                verifier_llm = get_llm()
                final_prompt = f"Query: {query}\nData: {results}\n"
                response = verifier_llm.invoke(final_prompt)
                
                st.success("Success!")
                st.markdown("### 📝 Here is what I found:")
                st.write(response.content)
                
            except Exception as e:
                st.error(f"Error: {str(e)}")


                