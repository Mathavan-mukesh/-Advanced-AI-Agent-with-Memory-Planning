from llama_cpp import Llama

MODEL_PATH = "/home/mathavan/llama.cpp/models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
llm = Llama(model_path=MODEL_PATH)

class AIAgent:
    def __init__(self):
        self.memory = []  # Store past conversation tuples: (user, assistant)
        self.max_memory_size = 10

    def remember(self, user_input, assistant_response):
        self.memory.append({"user": user_input, "assistant": assistant_response})
        if len(self.memory) > self.max_memory_size:
            self.memory.pop(0)

    def get_memory_text(self):
        history = ""
        for exchange in self.memory:
            history += f"User: {exchange['user']}\nAssistant: {exchange['assistant']}\n"
        return history

    def plan_tasks(self, user_input):
        if "plan" in user_input.lower():
            prompt = f"""
You are an AI planner. Break down the following user request into a clear, numbered list of 5-7 simple, actionable tasks. Use full sentences.

User Request:
{user_input}

Tasks:
1."""
            try:
                response = llm(prompt, max_tokens=200)
                tasks = response['choices'][0]['text'].strip()
                return tasks
            except Exception as e:
                print(f"Error in plan_tasks: {e}")
                return None
        return None

    def generate_response(self, user_input):
        memory_text = self.get_memory_text()
        tasks = self.plan_tasks(user_input)

        if tasks:
            prompt = f"""
You are a helpful assistant. The user request has been broken down into the following tasks:

{tasks}

Please provide a detailed plan for completing each task step-by-step.
"""
        else:
            prompt = f"""
The following is a conversation between a user and an AI assistant.
{memory_text}
User: {user_input}
Assistant (please respond concisely and stop after your answer):
"""

        try:
            # If your llama-cpp-python version supports stop sequences, you can add stop=["\nUser:", "\nAssistant:"]
            response = llm(prompt, max_tokens=150)
            reply = response['choices'][0]['text'].strip()

            # Optional post-processing to truncate response at first double newline or sentence-ending punctuation
            for delim in ["\n\n", ".", "!", "?"]:
                if delim in reply:
                    reply = reply.split(delim)[0] + delim
                    break

        except Exception as e:
            print(f"Error in generate_response: {e}")
            reply = "Sorry, I had trouble processing that. Could you please try again?"

        return reply

    def chat(self, user_input):
        reply = self.generate_response(user_input)
        self.remember(user_input, reply)
        return reply

if __name__ == "__main__":
    agent = AIAgent()

    print("Start chatting with the AI agent (type 'exit' to stop):")
    while True:
        user_text = input("You: ")
        if user_text.lower() == "exit":
            print("Goodbye!")
            break
        answer = agent.chat(user_text)
        print(f"AI: {answer}\n")
