import asyncio

from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.agents.web_surfer import MultimodalWebSurfer
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main():

    model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")

    multimodal_web_surfer = MultimodalWebSurfer(name="WebSurfer", model_client=model_client,
                        headless= False, animate_actions= True)

    team = RoundRobinGroupChat(participants=[multimodal_web_surfer], max_turns=3)

    await Console(team.run_stream(task="Navigate to Google and search for 'AutoGen framework Python'. Then summarize what "
                         "you find."))

    await multimodal_web_surfer.close()
    await model_client.close()

asyncio.run(main())