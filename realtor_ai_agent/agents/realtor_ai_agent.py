from tools.realtor_tools import getTools 
from prompts.realtor_system_prompt import SYSTEM_PROMPT 
from pydantic_ai import Agent 
from dotenv import load_dotenv 

load_dotenv()

agent = Agent(
    model = "openai:gpt-5.5",
    system_prompt = SYSTEM_PROMPT,
    tools = getTools()
)

async def analyseProperties(query : str):
    async with agent.run_stream(query) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')