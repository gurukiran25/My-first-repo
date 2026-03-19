import requests
import os

API_KEY = os.environ.get("GROQ_API_KEY", "")

messages = []
print("AI Chatbot Ready! Type quit to exit.")
print("-" * 40)

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    messages.append({"role": "user", "content": user_input})
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": "Bearer " + API_KEY, "Content-Type": "application/json"},
        json={"model": "llama-3.1-8b-instant", "messages": messages}
    )
    data = response.json()
    if "choices" in data:
        reply = data["choices"][0]["message"]["content"]
        print("Bot:", reply)
        messages.append({"role": "assistant", "content": reply})
    else:
        print("Error:", data.get("error", data))
    print("-" * 40)
