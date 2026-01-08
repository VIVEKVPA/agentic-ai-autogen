from autogen_agentchat.agents import AssistantAgent

from framework.mcp_config import MCPConfig


class AgentFactory:

    def __init__(self, model_client):
        self.model_client = model_client
        self.mcp_config = MCPConfig()


    def create_database_agent(self,system_message):
        database_agent = AssistantAgent( name="DBAgent", model_client=self.model_client,
                                         workbench=self.mcp_config.get_mysql_workbench(),
                                      system_message=system_message)

        return database_agent


    def create_api_agent(self,system_message):

        api_agent = AssistantAgent(name="APIAgent", model_client=self.model_client,
                       workbench=[self.mcp_config.get_rest_api_workbench(),self.mcp_config.get_file_system_workbench()],
                       system_message=system_message)

        return api_agent

    def create_fs_agent(self,system_message):

        fs_agent =AssistantAgent(name="FSAgent", model_client=self.model_client,
                       workbench=self.mcp_config.get_file_system_workbench(),
                       system_message=system_message)

        return fs_agent

    def create_excel_agent(self,system_message=None):

        excel_agent = AssistantAgent(name="ExcelAgent", model_client=self.model_client,
                       workbench=self.mcp_config.get_excel_workbench(),
                       system_message=system_message)

        return excel_agent