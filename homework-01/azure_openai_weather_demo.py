import os
import json
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Azure OpenAI configuration
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2025-01-01-preview"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def get_weather(location: str) -> str:
    """
    Simulated weather tool that returns weather information for a location.
    In a real implementation, this would call a weather API.
    """
    weather_data = {
        "Prague": "Sunny, 22°C",
        "London": "Cloudy, 18°C", 
        "New York": "Rainy, 16°C",
        "Paris": "Partly cloudy, 20°C",
        "Tokyo": "Clear, 25°C",
        "Bratislava": "Overcast, 19°C"
    }
    
    location_key = next((key for key in weather_data.keys() if key.lower() in location.lower()), None)
    if location_key:
        return f"Weather in {location_key}: {weather_data[location_key]}"
    else:
        return f"Weather data not available for {location}. Available locations: {', '.join(weather_data.keys())}"

# Tool definition for Azure OpenAI
weather_tool = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather information for a specific location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city or location to get weather for"
                }
            },
            "required": ["location"]
        }
    }
}

def chat_with_tools(user_message: str):
    """
    Main function that demonstrates the full conversation flow with tool calling
    """
    print(f"User: {user_message}")
    print("-" * 50)
    
    # Step 1: Send initial request to Azure OpenAI with tools
    messages = [
        {"role": "user", "content": user_message}
    ]
    
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
        messages=messages,
        tools=[weather_tool],
        tool_choice="auto"
    )
    
    message = response.choices[0].message
    print(f"Assistant: {message.content}")
    
    # Step 2: Check if the model wants to call a tool
    if message.tool_calls:
        print("\nTool calls requested:")
        
        # Add the assistant's response to messages
        messages.append(message)
        
        # Process each tool call
        for tool_call in message.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            
            print(f"- Calling {function_name} with args: {function_args}")
            
            # Call the appropriate function
            if function_name == "get_weather":
                function_result = get_weather(function_args["location"])
                print(f"- Tool result: {function_result}")
                
                # Add the tool result to messages
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": function_result
                })
        
        # Step 3: Send the tool results back to get final response
        print("\nGetting final response from assistant...")
        final_response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
            messages=messages
        )
        
        print(f"Assistant: {final_response.choices[0].message.content}")

if __name__ == "__main__":
    
    # Example conversation
    user_prompts = [
        "What's the weather like in Prague?",
        "Can you tell me the weather in London and Paris?",
        "How's the weather in Berlin today?"
    ]
    
    for prompt in user_prompts:
        chat_with_tools(prompt)
        print()