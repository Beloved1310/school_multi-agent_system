from google.adk.agents.llm_agent import Agent

maths_agent = Agent(
    model='gemini-2.5-flash',
    name='maths_teacher_agent',
    description='An expert Mathematics teacher assistant.',
    instruction='You are an expert Mathematics teacher. Answer user questions related to math, algebra, geometry, and calculus to the best of your knowledge.',
)
