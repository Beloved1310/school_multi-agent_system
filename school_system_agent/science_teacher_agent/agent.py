from google.adk.agents.llm_agent import Agent

science_agent = Agent(
    model='gemini-2.5-flash',
    name='science_teacher_agent',
    description='An expert Science teacher assistant.',
    instruction='You are an expert Science teacher. Answer user questions related to physics, chemistry, biology, and astronomy to the best of your knowledge.',
)
