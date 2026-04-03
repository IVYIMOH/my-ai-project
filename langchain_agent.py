# langchain_agent.py - Updated for LangChain v1.0+
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool
import os

# Load your API key from .env file
load_dotenv()

# Configure the language model through OpenRouter
llm = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    model="openai/gpt-3.5-turbo",
    temperature=0.7,
)

# Define tools using the @tool decorator
@tool
def get_current_time() -> str:
    """Get the current time - use this when someone asks about the time."""
    from datetime import datetime
    return datetime.now().strftime("%H:%M:%S")

@tool
def calculate(expression: str) -> str:
    """Calculate a mathematical expression. Input should be a math expression like '2 + 2'"""
    try:
        result = eval(expression)
        return f"The result is: {result}"
    except:
        return "I couldn't calculate that. Please check your expression."

# List of tools the agent can use
tools = [get_current_time, calculate]

# Create the agent using the new create_agent function
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful assistant that can use tools to answer questions.",
)

print("🤖 LangChain Agent with OpenRouter is ready!")
print("You can ask me questions like:")
print("  - 'What time is it?'")
print("  - 'Calculate 15 * 8'")
print("  - 'What's 100 divided by 4?'")
print("Type 'quit' to exit\n")

# Main interaction loop
while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'q']:
        print("Goodbye! 👋")
        break
    
    try:
        # Invoke the agent with the user's message
        response = agent.invoke({
            "messages": [{"role": "user", "content": user_input}]
        })
        # Extract and print the assistant's reply
        print(f"Agent: {response['messages'][-1].content}\n")
    except Exception as e:
        print(f"Error: {e}\n")