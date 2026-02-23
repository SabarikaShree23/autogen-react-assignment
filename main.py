import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient
from autogen_core.tools import FunctionTool
from autogen_core import CancellationToken

from tools import generate_test_case

# Initialize Ollama model (FREE)
model_client = OllamaChatCompletionClient(
    model="mistral",   # make sure this exists in ollama
    base_url="http://localhost:11434"
)

# Wrap tool properly
tools = [
    FunctionTool(
        generate_test_case,
        description="Generates complete structured test case from requirement."
    )
]

assistant = AssistantAgent(
    name="TestCase_Agent",
    model_client=model_client,
    tools=tools,
    system_message="""
You are a testing assistant.

When user gives a requirement,
you MUST call generate_test_case tool
and return the final structured output.

Do not explain.
Only use the tool.
"""
)


async def main():

    user_input = "User should be able to login with valid credentials."

    print("\n==============================")
    print("USER INPUT")
    print("==============================")
    print(user_input)

    response = await assistant.on_messages(
        [TextMessage(content=user_input, source="user")],
        cancellation_token=CancellationToken()
    )

    print("\n==============================")
    print("FINAL OUTPUT")
    print("==============================")
    print(response.chat_message.content)


if __name__ == "__main__":
    asyncio.run(main())