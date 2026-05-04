import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from ..models import get_default_model, TeacherResponse

prompt_path = os.path.join(os.path.dirname(__file__), '..', 'prompts', 'history.md')
with open(prompt_path, 'r') as f:
    history_instruction = f.read()

history_agent = Agent(
    model=get_default_model(),
    name='history_teacher_agent',
    description='An expert History teacher assistant.',
    instruction=history_instruction,
    tools=[google_search],
    output_schema=TeacherResponse
)
