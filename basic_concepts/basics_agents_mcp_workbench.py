import asyncio

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench
from dotenv import load_dotenv

load_dotenv ()


async def main ():
    filesystem_server_params = StdioServerParams ( command="npx",
                                                   args=[
                                                       "-y",
                                                       "@modelcontextprotocol/server-filesystem",
                                                       "/Users/SANexGenUser/PycharmProjects/agentic-ai-autogen"
                                                   ], read_timeout_seconds=60 )

    fs_workbench = McpWorkbench ( filesystem_server_params )

    async with fs_workbench as fs_wb:
        model_client = OpenAIChatCompletionClient ( model="gpt-4.1-mini" )
        assistant = AssistantAgent ( name="MathTutor", model_client=model_client, workbench=fs_wb,
                                     system_message="You are helpful Math tutor. Help the user, solve the math problem"
                                                    "When user says 'Thanks' or 'I am good' or 'Good bye' or similar, acknowledge and say "
                                                    "'LESSON COMPLETE' to end session" )

        student = UserProxyAgent ( name="Student" )

        team = RoundRobinGroupChat ( participants=[student, assistant],
                                     termination_condition=TextMentionTermination ( "LESSON COMPLETE" ) )

        await Console ( team.run_stream ( task="Help me. Tutor, feel free to create files for students learning" ) )
        await model_client.close ()


asyncio.run ( main () )
