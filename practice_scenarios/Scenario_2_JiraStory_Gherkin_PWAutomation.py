import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams


async def main():
    model_client = OpenAIChatCompletionClient( model="gpt-4.1-nano" )

    jira_server_params = StdioServerParams( command="docker",
                                            args=[
                                                "run", "-i", "--rm",
                                                "--dns", "8.8.8.8", "--dns", "1.1.1.1",
                                                "-e", "JIRA_URL",
                                                "-e", "JIRA_USERNAME",
                                                "-e", "JIRA_API_TOKEN",
                                                "ghcr.io/sooperset/mcp-atlassian:latest"
                                            ],
                                            env={
                                                "JIRA_URL": "https://pvivek6651.atlassian.net/",
                                                "JIRA_USERNAME": "pvivek6651@gmail.com",
                                                "JIRA_API_TOKEN": "ATATT3xFfGF0MhYdp380WH5qWgnSia7L46CahX1ANe9lAu9vtDq7-DqtgEVnLU3fuNCxsWgSGd00KkCyMd_7kJ0ZFOhVEnx17kfOtXrXMADsv3kMKjoa3SFIMEqsEMEfq0TDfvo0PtWdKxvAxy-vUJxEV0OctBPG8RAm5wOWZJIHJU1zCBvhhAw=E9143B57",
                                                "JIRA_PROJECTS_FILTER": "PAR"
                                            }, read_timeout_seconds=60 )

    jira_workbench = McpWorkbench( jira_server_params )

    playwright_server_params = StdioServerParams( command="npx",
                                                  args=["@playwright/mcp@latest"], read_timeout_seconds=60 )

    playwright_workbench = McpWorkbench( playwright_server_params )

    async with jira_workbench as jira_wb, playwright_workbench as playwright_wb:
        business_analyst = AssistantAgent( name="Analyst", model_client=model_client,
                                      workbench=jira_wb,
                                      system_message="Get Story details, You are an expert in writing scenarios for any requirements in BDD gherkin format")

        playwright_agent = AssistantAgent( name="BrowserAutomationAgent", model_client=model_client,
                                           workbench=playwright_wb,
                                           system_message="You are a Playwright automation expert. Take the BDD "
                                                          "Scenarios from Analyst, Use Playwright MCP tools to execute these scenarios and generate step-definitions for "
                                                          "each steps which should have executable Playwright commands. ")

        team = RoundRobinGroupChat( participants=[business_analyst, playwright_agent],
                                    termination_condition=TextMentionTermination( "TESTING COMPLETE" ) )

        await Console( team.run_stream( task="Analyst: \n"
                                             "1. Search for recent stories in PAR project\n"
                                             "2.Then design BDD Scenarios in gherkin format"
                                             "3. Use REAL URLs like: https://rahulshettyacademy.com/seleniumPractise/#/\n"

                                             "BrowserAutomationAgent:\n"
                                             "Once ready, automate this flow using Playwright MCP, generate step-definitions for BDD Scenarios and execute it." ) )

        # await model_client.close()


asyncio.run( main() )
