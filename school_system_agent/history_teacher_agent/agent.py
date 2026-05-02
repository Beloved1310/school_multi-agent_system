from google.adk.agents.llm_agent import Agent

history_agent = Agent(
    model='gemini-2.5-flash',
    name='history_teacher_agent',
    description='An expert History teacher assistant.',
    instruction='You are an expert History teacher. Answer user questions related to historical events, dates, and figures to the best of your knowledge.',
)
