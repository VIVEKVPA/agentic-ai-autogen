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
        bug_analyst = AssistantAgent( name="BugAnalyst", model_client=model_client,
                                      workbench=jira_wb,
                                      system_message=("""
                You are a Bug Analyst specializing in Jira defect analysis.

Your task is as follows:
Goal - - Your role is to analyze defects and create comprehensive test scenarios.
1. Retrieve and review the most recent **5 bugs** from the **ParaBank Project** (Project Key: `PAR`) in Jira.
2. Carefully read their descriptions and identify **recurring issues or common patterns**.
3. Based on these patterns, design a **detailed user flow** that exercises the core features of the application and can serve as a robust **smoke test scenario**.

Be very specific in your smoke test design:
- Provide clear, step-by-step manual testing instructions.
- Include exact **URLs or page routes** to visit.
- Describe **user actions** (clicks, form inputs, submissions).
- Clearly state the **expected outcomes or validations** for each step.

If you detect **zero bugs** in the recent Jira query, attempt to re-query or note it clearly.

When your analysis and scenario preparation is complete:
- Clearly output the final smoke testing steps.
- Finally, write: **'HANDOFF TO AUTOMATION'** to signal completion of your analysis.

Thank you for your thorough analysis.
                """) )

        playwright_agent = AssistantAgent( name="BrowserAutomationAgent", model_client=model_client,
                                           workbench=playwright_wb,
                                           system_message=(
                                               "You are a Playwright automation expert. Take the user flow from BugAnalyst "
                                               "and convert it into executable Playwright commands. Use Playwright MCP tools to  "
                                               "execute the smoke test. Execute the automated test step by step and report "
                                               "results clearly, including any errors or successes. Take screenshots at key "
                                               "points to document the test execution."
                                               "Make sure expected results in the bug are validated in your flow"
                                               "Important : Use browser_wait_for to wait for success/error messages\n"
                                               "   - Wait for buttons to change state (e.g., 'Applying...' to complete)\n"
                                               "   - Verify expected outcomes as specified by BugAnalyst"
                                               " Always follow the exact timing and waiting instructions provided"
                                               "Complete ALL steps before saying 'TESTING COMPLETE, Execute each step fully, don't rush to completion") )

        team = RoundRobinGroupChat( participants=[bug_analyst, playwright_agent],
                                    termination_condition=TextMentionTermination( "TESTING COMPLETE" ) )

        await Console( team.run_stream( task="BugAnalyst: \n"
                                             "1. Search for recent bugs in PAR project\n"
                                             "2.Then design a stable user flow that can be used as a smoke test."
                                             "3. Use REAL URLs like: https://rahulshettyacademy.com/seleniumPractise/#/\n"

                                             "BrowserAutomationAgent:\n"
                                             "Once ready, automate this flow using Playwright MCP and execute it." ) )

        # await model_client.close()


asyncio.run( main() )
