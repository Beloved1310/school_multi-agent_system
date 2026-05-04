import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from ..models import get_default_model, TeacherResponse

prompt_path = os.path.join(os.path.dirname(__file__), '..', 'prompts', 'science.md')
with open(prompt_path, 'r') as f:
    science_instruction = f.read()

science_agent = Agent(
    model=get_default_model(),
    name='science_teacher_agent',
    description='An expert Science teacher assistant.',
    instruction=science_instruction,
    tools=[google_search],
    output_schema=TeacherResponse
)
