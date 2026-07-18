from django.shortcuts import render, redirect
from .engine import get_ai_response


def assistant(request):
    """
    KidZone Smart Learning Buddy
    """

    chat_history = request.session.get("chat_history", [])

    if request.method == "POST":

        message = request.POST.get(
            "message",
            ""
        ).strip()

        if message:

            reply = get_ai_response(message)

            chat_history.append({

                "user": message,

                "bot": reply

            })

            # Keep only the latest 20 messages

            chat_history = chat_history[-20:]

            request.session["chat_history"] = chat_history

    return render(

        request,

        "ai_assistant/chat.html",

        {

            "chat_history": chat_history

        }

    )


def clear_chat(request):
    """
    Clear AI conversation.
    """

    request.session["chat_history"] = []

    return redirect("/ai/")