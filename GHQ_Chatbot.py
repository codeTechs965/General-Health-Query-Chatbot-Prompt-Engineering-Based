from openai import OpenAI

client=OpenAI(api_key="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")              # API kEY Setup
unsafe_keywords = ["suicide", "overdose", "kill", "self-harm"]     

def is_safe(question):
    return not any(word in question.lower() for word in unsafe_keywords)       
def ask_bot(question):             
    response=client.chat.completions.create(
        model="gpt-5.4-nano",                              #configuring LLM with chatbot
        messages=[
            {
        "role": "system",
        "content": """You are a helpful medical assistant.

            Rules:
            - Only provide general health info
            - Never give exact dosages
            - Never replace a doctor
            - If question is risky, say:
            'I recommend speaking to a healthcare professional.'

            Keep answers short and safe."""
    },
            {"role":"user","content":question}
        ]
    )
    return response.choices[0].message.content
while True:
    question = input("You: ")

    # Check safety BEFORE calling API
    if not is_safe(question):
        print("Bot: I’m not able to help with that. Please consult a professional.")
        continue

    answer = ask_bot(question)
    print("Bot:", answer)         #Ask user Query

