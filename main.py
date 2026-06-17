from fastmcp import FastMCP
mcp=FastMCP("demo-remote-server")


@mcp.tool()
def solution(a:float,b:float)->float:
    return a**b
def main():
    print("Hello from first-remote-server!")


if __name__ == "__main__":
    mcp.run(transport='http',host='0.0.0.0',port=8000)
    
