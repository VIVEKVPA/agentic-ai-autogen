import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()

async def main():

    model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")
    agent_1 = AssistantAgent(name="MathTeacher", model_client=model_client,
                   system_message="You are a Mathematician, Explain concepts clearly and ask follow up questions")

    agent_2 = AssistantAgent(name="Student", model_client=model_client,
                             system_message="You are a curious student. Ask questions and show your extraordinary thinking process")

    team = RoundRobinGroupChat(participants=[agent_1, agent_2],
                               termination_condition=MaxMessageTermination(max_messages=6))

    await Console(team.run_stream(task="Let's discuss what is multiplication and how it works"))
    await model_client.close()

asyncio.run(main())