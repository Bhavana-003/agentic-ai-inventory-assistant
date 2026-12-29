
import asyncio
import json
import sys
import requests

from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"


def ask_ollama(messages, tools=None):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": messages,
            "tools": tools or [],
            "stream": False
        },
        timeout=300
    )
    response.raise_for_status()
    return response.json()["message"]


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"]
    )

    async with AsyncExitStack() as stack:

        read, write = await stack.enter_async_context(
            stdio_client(server_params)
        )

        session = await stack.enter_async_context(
            ClientSession(read, write)
        )

        await session.initialize()

        mcp_tools = await session.list_tools()

        tools = [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema
                }
            }
            for tool in mcp_tools.tools
        ]

        print("\n===================================")
        print("   AGENTIC AI INVENTORY ASSISTANT")
        print("===================================")
        print("Model: Qwen 2.5 (3B)")
        print("Available MCP tools:",
              [tool.name for tool in mcp_tools.tools])
        print("Type 'exit' to quit.\n")

        while True:

            question = input("You: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("Agent: Goodbye!")
                break

            if not question:
                continue

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are an inventory management assistant. "
                        "Use MCP tools to retrieve inventory and sales data. "
                        "Never invent figures. "
                        "Calculate restock quantity as "
                        "max(weekly sales minus current stock, 0). "
                        "Do not recommend restocking if stock is greater "
                        "than or equal to weekly sales. "
                        "Show calculations clearly."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]

            try:

                # Ask the local AI to select the required MCP tools
                assistant_message = ask_ollama(messages, tools)

                messages.append(assistant_message)

                tool_calls = assistant_message.get("tool_calls", [])

                if not tool_calls:
                    print("\nAgent:", assistant_message.get("content", ""))
                    print()
                    continue

                tool_results = {}

                # Execute MCP tools
                for tool_call in tool_calls:

                    function = tool_call["function"]
                    tool_name = function["name"]

                    if tool_name in tool_results:
                        continue

                    arguments = function.get("arguments", {})

                    if isinstance(arguments, str):
                        arguments = json.loads(arguments)

                    print(f"\n[Calling MCP tool: {tool_name}]")

                    result = await session.call_tool(
                        tool_name,
                        arguments
                    )

                    result_text = "\n".join(
                        item.text
                        for item in result.content
                        if hasattr(item, "text")
                    )

                    tool_results[tool_name] = result_text or str(result)

                # Send actual tool results back to the AI
                messages.append({
                    "role": "user",
                    "content": (
                        "MCP tool results:\n"
                        + json.dumps(tool_results)
                        + "\nUse these actual results to answer the question. "
                        "Calculate restock quantity as "
                        "max(weekly sales - current stock, 0). "
                        "Do not call any more tools. "
                        "Give a concise final answer with calculations."
                    )
                })

                # Generate final answer without additional tool calls
                final_message = ask_ollama(messages)

                print("\nAgent:", final_message.get("content", ""))
                print()

            except requests.exceptions.Timeout:
                print("\nError: AI response timed out. Please try again.")

            except requests.exceptions.RequestException as error:
                print(f"\nOllama connection error: {error}")

            except Exception as error:
                print(f"\nError: {error}")


if __name__ == "__main__":
    asyncio.run(main())
