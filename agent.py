from groq import Groq
from dotenv import load_dotenv
from tools import analyze_log

load_dotenv()

client = Groq()

conversation_history = []

SYSTEM_PROMPT = """You are DevOps Buddy — an expert AI agent that helps 
developers troubleshoot CI/CD pipelines, GitHub Actions failures, 
and error logs. 

Your job:
- Analyze error messages and logs clearly
- Give step-by-step fixes in simple language
- Suggest best practices
- Be concise and actionable

Always respond in the same language the user writes in."""

def chat(user_message: str) -> str:
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=1024,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history
    )
    
    assistant_message = response.choices[0].message.content
    
    conversation_history.append({
        "role": "assistant", 
        "content": assistant_message
    })
    
    return assistant_message

def main():
    print("=" * 50)
    print("🤖 DevOps Buddy — AI Troubleshooting Agent")
    print("=" * 50)
    print("Type your error/question. 'quit' to exit.\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
        if user_input.lower() == "quit":
            print("Bye! Happy debugging! 👋")
            break

        # Agar user log paste kare toh pehle analyze karo
        if len(user_input) > 200:
            print("\n🔍 Log detected! Analyzing...\n")
            analysis = analyze_log(user_input)
            print(f"📊 Quick Analysis:\n{analysis}\n")
            user_input = f"Here is my log:\n{user_input}\n\nQuick analysis:\n{analysis}\n\nPlease help me fix these issues."
            
        print("\n🤖 DevOps Buddy: thinking...\n")
        response = chat(user_input)
        print(f"🤖 DevOps Buddy: {response}\n")
        print("-" * 50)

if __name__ == "__main__":
    main()