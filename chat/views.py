from django.shortcuts import render

from .forms import ChatForm
from ingestion.rag_pipeline import ask_question


def chat(request):

    answer = ""

    if request.method == "POST":

        form = ChatForm(request.POST)

        if form.is_valid():

            question = form.cleaned_data["question"]

            answer = ask_question(question)

    else:

        form = ChatForm()

    context = {
        "form": form,
        "answer": answer,
    }

    return render(request, "chat/chat.html", context)