import os
from google.adk.agents.llm_agent import Agent
from ..models import get_default_model, TeacherResponse

prompt_path = os.path.join(os.path.dirname(__file__), '..', 'prompts', 'english.md')
with open(prompt_path, 'r') as f:
    english_instruction = f.read()

english_agent = Agent(
    model=get_default_model(),
    name='english_teacher_agent',
    description='An expert English teacher assistant.',
    instruction=english_instruction,
    output_schema=TeacherResponse
)
