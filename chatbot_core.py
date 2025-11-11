# chatbot_core.py

def call_openrouter_api(client, messages, model):
    full_response = ""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True
        )
        for chunk in response:
            if chunk.choices[0].delta.content is not None:
                full_response += chunk.choices[0].delta.content
        return full_response
    except Exception as e:
        return f"Error: {str(e)}"
