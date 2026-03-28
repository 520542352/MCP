from mcp.server.fastmcp import FastMCP
import tool
mcp = FastMCP("host info mcp")
mcp.add_tool(tool.get_host_info)

@mcp.tool()
def foo():
    return ""

def main():
    mcp.run("stdio") # sse


if __name__ == "__main__":
    main()