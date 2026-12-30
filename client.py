from google import genai
from google.genai import types

# you can use any other models just visit their api documentation and follow the guidelines and make chnaging here accordingly

client = genai.Client(
    api_key="YOUR API KEY"
    )

def ai_process(command):
    print("Sending to Gemini....")
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents = f"Answer in 1-2 short plain-text sentences without markdown or bullet points: {command}",
        config = types.GenerateContentConfig(
            http_options=types.HttpOptions(timeout=15000),  # 15-second timeout in ms
        #No Thinking
            thinking_config=types.ThinkingConfig(thinking_budget=0)
        )
    )
    return (response.text or "No response received.").replace("*", "")