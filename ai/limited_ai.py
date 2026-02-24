from gpt4all import GPT4All

model_path = r"C:\Users\HP\AppData\Local\nomic.ai\GPT4All\Phi-3-mini-4k-instruct.Q4_0.gguf"
model = GPT4All(model_path)

def ai_reply(user_input):

    prompt = f"""
You are a Medicare call center agent.
Reply in ONE short sentence only.
Maximum 15 words.
Be natural and polite.
User said: {user_input}
"""

    response = model.generate(prompt, max_tokens=40)
    return response.strip().replace("\n", " ")