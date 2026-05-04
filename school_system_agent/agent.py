import os
from google.adk.agents.llm_agent import Agent
from .models import get_default_model
from .english_teacher_agent.agent import english_agent
from .maths_teacher_agent.agent import maths_agent
from .history_teacher_agent.agent import history_agent
from .science_teacher_agent.agent import science_agent

prompt_path = os.path.join(os.path.dirname(__file__), 'prompts', 'coordinator.md')
with open(prompt_path, 'r') as f:
    coordinator_instruction = f.read()

root_agent = Agent(
    model=get_default_model(),
    name='coordinator_agent',
    description='A principal/coordinator that routes user questions to the appropriate subject teacher.',
    instruction=coordinator_instruction,
    sub_agents=[english_agent, maths_agent, history_agent, science_agent]
)
