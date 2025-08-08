# Aryan's Final AI Chatbot for Hex Softwares Internship Task 1
# Created by Aryan Sharma

from datetime import datetime

print("🤖 AryanBot: नमस्ते! मैं AryanBot हूं — AI और Daily Life का Expert Bot 🤖")
print("🤖 AryanBot: आप मुझसे Daily Life और AI से जुड़े सवाल पूछ सकते हैं।\n")

while True:
    user_input = input("You: ").lower()

    # Greetings
    if "hello" in user_input or "hi" in user_input:
        print("🤖 AryanBot: Hello! कैसे हो आप?")
    elif "how are you" in user_input:
        print("🤖 AryanBot: मैं बढ़िया हूं! आप कैसे हो?")
    elif "your name" in user_input or "who are you" in user_input:
        print("🤖 AryanBot: मेरा नाम AryanBot है, मुझे Aryan Sharma ने बनाया है।")

    # Time & Date
    elif "time" in user_input or "samay" in user_input:
        now = datetime.now().strftime("%H:%M")
        print(f"🤖 AryanBot: अभी का समय है {now}")
    elif "date" in user_input or "aaj ka din" in user_input or "today" in user_input:
        today = datetime.now().strftime("%A, %d %B %Y")
        print(f"🤖 AryanBot: आज {today} है।")

    # Emotional responses
    elif "i am sad" in user_input or "lonely" in user_input:
        print("🤖 AryanBot: चिंता मत करो, मैं हमेशा यहां हूं 😊")

    # AI Related Questions
    elif "what is ai" in user_input or "artificial intelligence" in user_input:
        print("🤖 AryanBot: AI यानी Artificial Intelligence, जिसमें मशीनें इंसानों जैसी सोच और निर्णय लेने की क्षमता रखती हैं।")
    elif "what is machine learning" in user_input:
        print("🤖 AryanBot: Machine Learning AI का हिस्सा है, जिसमें सिस्टम डेटा से खुद सीखते हैं।")
    elif "what is deep learning" in user_input:
        print("🤖 AryanBot: Deep Learning एक advanced ML टेक्निक है जो neural networks का उपयोग करती है।")
    elif "what is chatbot" in user_input:
        print("🤖 AryanBot: Chatbot एक computer program है जो इंसानों से बातचीत कर सकता है, जैसे मैं अभी कर रहा हूं।")
    elif "what is nlp" in user_input:
        print("🤖 AryanBot: NLP यानी Natural Language Processing — जिससे मशीनें इंसानी भाषा समझ