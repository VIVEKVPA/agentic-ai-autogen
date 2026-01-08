import asyncio
import json

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main():

    model_client = OpenAIChatCompletionClient(model="gpt-5-nano")

    agent_1 = AssistantAgent(name="Helper", model_client=model_client)

    agent_2 = AssistantAgent(name="BackupHelper", model_client=model_client)


    await Console(agent_1.run_stream(task="My best friend is Punch kaka"))
    state = await agent_1.save_state()
    with open( "../memory.json", "w" ) as f:
        json.dump(state, f, default=str)

    with open( "../memory.json", "r" ) as f:
        saved_state = json.load(f)

    await agent_2.load_state(saved_state)

    await Console(agent_2.run_stream(task="Who is my best friend"))
    await model_client.close()


asyncio.run(main())


