import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()

async def main():


    model_client = OpenAIChatCompletionClient(model="gpt-5-mini")
    assistant = AssistantAgent(name="MathTutor", model_client=model_client,
                               system_message="You are helpful Math tutor. Help the user, solve the math problem"
                               "When user says 'Thanks' or 'I am good' or 'Good bye' or similar, acknowledge and say 'LESSON COMPLETE' to end session")


    student = UserProxyAgent(name="Student")

    team = RoundRobinGroupChat(participants=[student, assistant],
                        termination_condition=TextMentionTermination("LESSON COMPLETE"))

    await Console(team.run_stream(task="Help me"))

asyncio.run(main())