from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.session import ClientSession
import asyncio

async def main():
    server = StdioServerParameters(
        command="python",
        args=["with_mcp/server.py"]
    )

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result1 = await session.call_tool(
                "create_invoice",
                {"customer": "John Doe", "amount": 150}
            )

            invoice_text = " ".join([c.text for c in result1.content])

            result2 = await session.call_tool(
                "send_email",
                {"customer": "John Doe", "invoice": invoice_text}
            )

            print(result2.content[0].text)

if __name__ == "__main__":
    asyncio.run(main())