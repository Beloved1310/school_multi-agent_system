from google.adk.agents.llm_agent import Agent
from .english_teacher_agent.agent import english_agent
from .maths_teacher_agent.agent import maths_agent
from .history_teacher_agent.agent import history_agent
from .science_teacher_agent.agent import science_agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='coordinator_agent',
    description='A principal/coordinator that routes user questions to the appropriate subject teacher.',
    instruction='You are the school principal coordinator. For single-subject questions, route the user to the appropriate teacher agent. If a user asks a multi-part question spanning multiple subjects, query each relevant teacher agent sequentially, collect their answers, and then synthesize a single, combined final response for the user. IMPORTANT: Always narrate your process to the user by explicitly stating which teacher(s) you are consulting before you give the final answer.',
    sub_agents=[english_agent, maths_agent, history_agent, science_agent]
)
