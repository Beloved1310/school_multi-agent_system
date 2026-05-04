import os
import math
from google.adk.agents.llm_agent import Agent
from ..models import get_default_model, TeacherResponse

def calculator(expression: str) -> str:
    """A calculator to evaluate mathematical expressions."""
    try:
        # A safer eval using simple operations
        return str(eval(expression, {"math": math, "__builtins__": {}}))
    except Exception as e:
        return f"Error evaluating: {e}"


prompt_path = os.path.join(os.path.dirname(__file__), '..', 'prompts', 'maths.md')
with open(prompt_path, 'r') as f:
    maths_instruction = f.read()

maths_agent = Agent(
    model=get_default_model(),
    name='maths_teacher_agent',
    description='An expert Mathematics teacher assistant.',
    instruction=maths_instruction,
    tools=[calculator],
    output_schema=TeacherResponse
)
