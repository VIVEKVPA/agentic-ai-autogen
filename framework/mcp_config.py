from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench


class MCPConfig:

    def get_mysql_workbench (self):
        sql_server_params = StdioServerParams ( command="C:/Users/SANexGenUser/.local/bin/uv",
                                                args=[
                                                    "--directory",
                                                    "C:/Users/SANexGenUser/AppData/Local/Programs/Python/Python313/Lib/site-packages",
                                                    "run",
                                                    "mysql_mcp_server"
                                                ],
                                                env={
                                                    "MYSQL_HOST": "localhost",
                                                    "MYSQL_PORT": "3306",
                                                    "MYSQL_USER": "root",
                                                    "MYSQL_PASSWORD": "DemoTest*765",
                                                    "MYSQL_DATABASE": "rahulshettyacademy"
                                                },
                                                read_timeout_seconds=60
                                                )

        return McpWorkbench ( server_params=sql_server_params )

    def get_rest_api_workbench (self):
        api_server_params = StdioServerParams ( command="node",
                                                args=[
                                                    "C:/Users/SANexGenUser/AppData/Roaming/npm/node_modules/dkmaker-mcp-rest-api/build/index.js"
                                                ],
                                                env={
                                                    "REST_BASE_URL": "https://rahulshettyacademy.com",
                                                    "HEADER_Accept": "application/json"
                                                }, read_timeout_seconds=60 )

        return McpWorkbench ( server_params=api_server_params )

    def get_file_system_workbench (self):
        fs_server_params = StdioServerParams ( command="npx",
                                               args=[
                                                   "-y",
                                                   "@modelcontextprotocol/server-filesystem",
                                                   "/Users/SANexGenUser/Desktop/IntPrep/Data"
                                               ], read_timeout_seconds=60 )

        return McpWorkbench ( server_params=fs_server_params )

    def get_excel_workbench (self):
        excel_server_params = StdioServerParams ( command="uvx",
                                                  args=["excel-mcp-server", "stdio"], read_timeout_seconds=60 )

        return McpWorkbench ( server_params=excel_server_params )
