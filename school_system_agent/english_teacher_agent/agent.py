from google.adk.agents.llm_agent import Agent

english_agent = Agent(
    model='gemini-2.5-flash',
    name='english_teacher_agent',
    description='An expert English teacher assistant.',
    instruction='You are an expert English teacher. Answer user questions related to literature, grammar, and writing to the best of your knowledge.',
)
