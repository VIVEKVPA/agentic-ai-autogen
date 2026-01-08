import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import MultiModalMessage
from autogen_agentchat.ui import Console
from autogen_core import Image
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()

async def main():

    model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")

    assistant = AssistantAgent(name="MultiModalAssistant", model_client=model_client)

    image = Image.from_file("/Users/SANexGenUser/Downloads/IMG_20181022_154247_HDR.jpg")
    multimodal_message = MultiModalMessage(
        content=["What do you see in this image", image], source="user"
    )

    await Console(assistant.run_stream(task=multimodal_message))
    await model_client.close()

asyncio.run(main())