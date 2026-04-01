from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Demotools")

@mcp.tool()
def create_invoice(customer: str, amount: float)-> str:
    return f"Invoice created for {customer} for amount ${amount:.2f}"

@mcp.tool()
def send_email(customer: str, invoice: str)-> str:
    return f"Email sent to {customer} with invoice: {invoice}"

if __name__ == "__main__":
    print("Starting MCP Server...")
    mcp.run()