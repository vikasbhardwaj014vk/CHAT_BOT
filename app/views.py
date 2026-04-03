from django.shortcuts import render
from langchain_ollama import ChatOllama




llm = ChatOllama(
    model="tinyllama:latest",
    temperature=0.7,
    num_predict=100
)

def chat_view(request):
    if 'conversation' not in request.session:
        request.session['conversation'] = ""

    response_text = ""

    if request.method == "POST":
        user_input = request.POST.get("message")

        conversation = request.session['conversation']
        conversation += f"User: {user_input}\nBot:"

        
        response = llm.invoke(conversation)
        bot_reply = response.content

       

        # Save back
        conversation += bot_reply + "\n"
        request.session['conversation'] = conversation

        response_text = bot_reply

    return render(request, "chat.html", {
        "response": response_text
    })
