Simple demonstration of Azure OpenAI API with tool calling functionality using a weather tool.

## Setup

1. Install required dependencies:
```bash
pip install openai python-dotenv
```

2. Configure environment variables in `.env` file:
```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4.1
```

3. Run the demo:
```bash
python azure_openai_weather_demo.py
```

## How it works

The script demonstrates a complete tool calling workflow:

1. **User prompt** - asks about weather
2. **LLM request** - sends request with available tools
3. **Tool call** - LLM decides to call weather tool
4. **Tool execution** - script executes the weather function
5. **Final response** - LLM provides answer using tool results

## Available locations

The demo includes weather data for:
- Prague
- London
- New York
- Paris
- Tokyo
- Bratislava