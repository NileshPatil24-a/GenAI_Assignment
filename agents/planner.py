from pydantic import BaseModel, Field
from typing import List
from llm.provider import get_llm

class TaskStep(BaseModel):
    tool: str = Field(description="The tool to use: 'github' or 'weather'")
    query: str = Field(description="The specific search query or city name")

class Plan(BaseModel):
    steps: List[TaskStep]

class Planner:
    def __init__(self):
        self.llm = get_llm().with_structured_output(Plan)

    def generate_plan(self, user_query):
        prompt = f"""You are a planning agent. Analyze the user's request and create steps.

Available tools:
- "github": Search GitHub repositories
- "weather": Get weather information for a city

User request: {user_query}

Create ONE step with the appropriate tool. Return a JSON with a single step."""
        return self.llm.invoke(prompt)


def get_planner_agent():
    """Compatibility adapter expected by `main.py`.

    Returns an object with an `invoke(query)` method that returns the
    structured `Plan` produced by the `Planner`.
    """
    planner = Planner()

    class _Agent:
        def __init__(self, planner):
            self._planner = planner

        def invoke(self, query: str):
            return self._planner.generate_plan(query)

    return _Agent(planner)