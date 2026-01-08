import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()

async def main():

    model_client = OpenAIChatCompletionClient(model="gpt-4.1-mini")

    assistant = AssistantAgent(name="assistant", model_client=model_client)
    await Console(assistant.run_stream(task="What is Golgumbaz?"))
    await model_client.close()

asyncio.run(main())